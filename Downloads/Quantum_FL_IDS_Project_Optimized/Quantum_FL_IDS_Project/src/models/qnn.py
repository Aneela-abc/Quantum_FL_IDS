"""4-qubit PennyLane QNN used by the real experiment.
Requires: pip install pennylane
"""
from __future__ import annotations
import numpy as np

N_QUBITS = 4
N_LAYERS = 2
N_WEIGHTS = N_QUBITS * N_LAYERS * 3

def _qml():
    try:
        import pennylane as qml
        from pennylane import numpy as pnp
        return qml, pnp
    except ImportError as e:
        raise ImportError('PennyLane is required for real QNN execution. Run: pip install pennylane') from e

def make_qnode():
    qml, pnp = _qml()
    dev = qml.device('default.qubit', wires=N_QUBITS)
    @qml.qnode(dev, interface='autograd')
    def circuit(x, weights):
        qml.AngleEmbedding(x, wires=range(N_QUBITS), rotation='Y')
        shaped = qml.math.reshape(weights, (N_LAYERS, N_QUBITS, 3))
        qml.StronglyEntanglingLayers(shaped, wires=range(N_QUBITS))
        return qml.expval(qml.PauliZ(0))
    return circuit

def predict_proba(X, weights):
    circuit = make_qnode()
    vals = np.array([float(circuit(x, weights)) for x in X])
    return (1.0 - vals) / 2.0

def train_local(X, y, initial_weights, epochs=1, batch_size=100, lr=0.1, seed=42):
    qml, pnp = _qml()
    circuit = make_qnode()
    weights = pnp.array(initial_weights, requires_grad=True)
    opt = qml.AdamOptimizer(stepsize=lr)
    rng = np.random.default_rng(seed)
    def loss(w, xb, yb):
        probs = pnp.stack([(1-circuit(x,w))/2 for x in xb])
        return pnp.mean((probs - yb)**2)
    for _ in range(epochs):
        order = rng.permutation(len(X))
        for start in range(0, len(X), batch_size):
            b = order[start:start+batch_size]
            weights = opt.step(lambda w: loss(w, X[b], y[b]), weights)
    return np.asarray(weights, dtype=np.float64)
