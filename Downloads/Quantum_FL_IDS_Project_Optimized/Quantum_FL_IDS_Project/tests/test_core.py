import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
import numpy as np
from src.federated.aggregation import fedavg, coordinate_median, trimmed_mean
from src.security.secure_channel import (
    classical_x25519_session, mlkem768_session, hybrid_session,
    encrypt_weights, decrypt_weights,
    encrypt_client_update, decrypt_client_update,
    encrypt_server_broadcast, decrypt_server_broadcast,
    HybridSigner
)

def main():
    # Test Robust Aggregation
    W=[np.ones(24),np.ones(24)*2,np.ones(24)*100,np.ones(24)*2.1,np.ones(24)*1.9]
    assert coordinate_median(W)[0]==2
    assert trimmed_mean(W,1)[0] < 3
    assert fedavg(W)[0] > 20
    
    # Test Classical Session
    c_key, _, c_bytes = classical_x25519_session()
    assert len(c_key) == 32
    assert c_bytes == 32

    # Test Post-Quantum ML-KEM-768 Session
    p_key, _, p_bytes = mlkem768_session()
    assert len(p_key) == 32
    assert p_bytes == 1088

    # Test Hybrid Session (X25519 + ML-KEM-768)
    h_key, _, h_bytes = hybrid_session()
    assert len(h_key) == 32
    assert h_bytes == 1120

    # Test AES-256-GCM Payload Serialization
    w = np.arange(24, dtype=float)
    p_up = encrypt_client_update(w, h_key)
    r_up = decrypt_client_update(p_up, h_key)
    assert np.allclose(w, r_up)
    assert len(p_up) == 124  # 12-byte IV + 96-byte weights + 16-byte GCM tag

    # Test Server Broadcast Downlink
    p_down = encrypt_server_broadcast(w, h_key)
    r_down = decrypt_server_broadcast(p_down, h_key)
    assert np.allclose(w, r_down)

    # Test Hybrid Digital Signature
    signer = HybridSigner()
    sig = signer.sign(p_up)
    assert signer.verify(p_up, sig)
    assert not signer.verify(p_up + b'tampered', sig)

    print('Core tests passed: Aggregation, Classical/PQC/Hybrid sessions, AES-GCM (124 bytes), Uplink/Downlink, and Signatures verified.')

if __name__=='__main__':
    main()
