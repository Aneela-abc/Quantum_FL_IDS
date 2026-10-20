from __future__ import annotations
import time
import numpy as np
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from .aggregation import fedavg, coordinate_median, trimmed_mean
from ..attacks.poisoning import scale_weights
from ..security.secure_channel import (
    create_session,
    encrypt_client_update, decrypt_client_update,
    encrypt_server_broadcast, decrypt_server_broadcast
)

def run_federated(clients, Xtest, ytest, train_fn, predict_fn, rounds=8, aggregation='fedavg', attack=None, seed=42, mode='hybrid'):
    """Federated learning orchestrator with hybrid PQC secure channel.
    Secures both:
    1. Uplink: Client -> Server local model update
    2. Downlink: Server -> Client global model broadcast
    Supports robust aggregations ('fedavg', 'median', 'trimmed') and adversarial poisoning attacks.
    """
    rng = np.random.default_rng(seed)
    global_w = rng.normal(0, 0.05, 24)
    history = []
    keys = []
    hs_ms = 0.0
    hs_bytes = 0

    # Hybrid Post-Quantum Handshake with each client
    for _ in clients:
        key, t, b = create_session(mode)
        keys.append(key)
        hs_ms += t
        hs_bytes += b

    for r in range(1, rounds + 1):
        updates = []
        sizes = []
        crypto_ms = 0.0

        # Downlink: Broadcast global model encrypted under each client's session key
        t_down = time.perf_counter()
        received_global = []
        for cid in range(len(clients)):
            p_down = encrypt_server_broadcast(global_w, keys[cid])
            w_down = decrypt_server_broadcast(p_down, keys[cid])
            received_global.append(w_down)
        crypto_ms += (time.perf_counter() - t_down) * 1000

        # Uplink: Clients train locally and send encrypted model updates
        for cid, (Xc, yc) in enumerate(clients):
            local_y = yc.copy()
            if attack == 'label_flip' and cid == 0:
                local_y = 1 - local_y
            
            # Local training starting from decrypted global model
            w = train_fn(Xc, local_y, received_global[cid].copy(), seed=seed + r + cid)
            
            if attack == 'scale10' and cid == 0:
                w = scale_weights(w, 10.0)

            # Uplink encrypted transmission
            t_up = time.perf_counter()
            payload = encrypt_client_update(w, keys[cid])
            recovered = decrypt_client_update(payload, keys[cid])
            crypto_ms += (time.perf_counter() - t_up) * 1000

            updates.append(recovered)
            sizes.append(len(Xc))

        # Server-side Robust Aggregation
        if aggregation == 'fedavg':
            global_w = fedavg(updates, sizes)
        elif aggregation == 'median':
            global_w = coordinate_median(updates)
        elif aggregation == 'trimmed':
            global_w = trimmed_mean(updates, trim=1)
        else:
            raise ValueError(f"Unknown aggregation: {aggregation}")

        # Evaluate current global model
        p = predict_fn(Xtest, global_w)
        pred = (p > 0.5).astype(int)
        history.append({
            'round': r,
            'accuracy': float(accuracy_score(ytest, pred)),
            'f1': float(f1_score(ytest, pred, zero_division=0)),
            'precision': float(precision_score(ytest, pred, zero_division=0)),
            'recall': float(recall_score(ytest, pred, zero_division=0)),
            'crypto_ms': crypto_ms
        })

    return global_w, history, {'handshake_ms': hs_ms, 'handshake_bytes': hs_bytes, 'mode': mode}
