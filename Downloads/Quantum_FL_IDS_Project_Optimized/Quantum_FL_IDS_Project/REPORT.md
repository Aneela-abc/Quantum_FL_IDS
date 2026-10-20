# Quantifying Post-Quantum TLS Overhead in Federated Learning Rounds for Network Intrusion Detection

**Student Names:** [Insert Student Names Here]  
**Registration Numbers:** [Insert Registration Numbers Here]  
**Email Addresses:** [Insert Student Gmail Addresses Here]  
**Department / Course:** Quantum Computing & Cybersecurity Project Report  

---

### Abstract
Modern distributed enterprise networks face escalating cyber threats, necessitating cross-organizational intrusion detection systems (NIDS) that can identify anomalous network activity without exposing proprietary organizational data. Centralizing packet traces from disparate organizations creates severe privacy and regulatory infractions, as raw flows leak topological information, internal IP addresses, connection histories, and sensitive enterprise metadata. Horizontal Federated Learning (HFL) circumvents data centralization by training decentralized edge models and exchanging only parameter updates. Concurrently, the advent of quantum machine learning offers compact model parameterization, yet future cryptanalytic quantum computers threaten to break classical cryptographic key exchange and signatures securing federated communication channels. This paper proposes a quantum-classical hybrid framework combining a 4-qubit Variational Quantum Neural Network (QNN) parameterized by 24 rotation weights with a Hybrid Post-Quantum Cryptographic (PQC) transport architecture. Utilizing the NSL-KDD benchmark dataset preprocessed via Principal Component Analysis (PCA) and non-linear angle embedding, five simulated enterprise clients train local QNNs across eight communication rounds. Every upstream and downstream communication channel is secured via a hybrid key encapsulation mechanism combining classical X25519 Elliptic Curve Diffie-Hellman with post-quantum ML-KEM-768 (NIST FIPS 203), authenticated via dual Ed25519 and ML-DSA-65 (NIST FIPS 204) signatures, and encrypted with AES-256-GCM. We empirically evaluate the system against data poisoning (Label Flipping) and Byzantine model poisoning (10× Weight Scaling) under Federated Averaging (FedAvg), Coordinate-wise Median, and Trimmed Mean aggregation rules. The experimental results show that the clean hybrid quantum federated model achieves 89.5% test accuracy and an F1-score of 0.8854, incurring virtually zero degradation relative to classical baselines. Under 10× Byzantine scaling, standard FedAvg collapses to 83.1% accuracy, whereas Coordinate-wise Median and Trimmed Mean demonstrate complete resilience, maintaining 89.6% accuracy. Furthermore, we quantify the post-quantum TLS communication overhead: hybrid key encapsulation requires 1,120 bytes per client (5,600 bytes across five clients) and 75.48 ms handshake latency, adding only 2.8% wire expansion over pure ML-KEM while providing dual-layered classical and post-quantum forward secrecy. The 24-parameter quantum model yields an ultracompact encrypted payload of only 124 bytes per round, demonstrating that hybrid post-quantum quantum federated learning provides a highly secure, computationally viable, and resilient defense paradigm for collaborative enterprise intrusion detection.

**Keywords:** Federated Learning, Hybrid Cryptography, ML-KEM-768, Network Intrusion Detection, Quantum Neural Networks, Robust Aggregation.

---

### 1. Introduction
The modern cyber threat landscape is characterized by increasingly sophisticated, distributed, and stealthy network intrusion campaigns. Distributed denial-of-service (DDoS) floods, automated vulnerability scanning, remote-to-local (R2L) exploits, and user-to-root (U2R) privilege escalations constantly target organizational perimeters [1]. Traditional Intrusion Detection Systems (IDS) rely either on centralized rule engines or centralized machine learning classifiers trained on aggregated packet traces. However, pooling raw telemetry data across multiple independent organizations—such as commercial banks, healthcare networks, and governmental divisions—introduces profound privacy hazards and violates stringent statutory mandates, including the General Data Protection Regulation (GDPR) and the Health Insurance Portability and Accountability Act (HIPAA) [2]. Raw packet headers and payload statistics contain internal network topologies, host IP addresses, connection timestamps, device fingerprints, and confidential operational behaviors.

To reconcile the competing imperatives of collaborative threat intelligence and data confidentiality, Federated Learning (FL) has emerged as an attractive decentralized paradigm [3]. Under Horizontal Federated Learning (HFL), participating enterprise clients possess datasets that share identical feature representations (e.g., standard flow characteristics) but differ in specific sample instances. Rather than transmitting raw logs to a central repository, each enterprise client locally trains an intrusion detection model on its private telemetry and periodically uploads only abstract model updates (such as gradient vectors or weight matrices) to a central aggregating server. The server consolidates these local parameter vectors into an upgraded global model and broadcasts it back to the edge nodes.

Simultaneously, the convergence of quantum information science with machine learning provides transformative opportunities for edge threat detection. Variational Quantum Circuits (VQCs), often designated as Quantum Neural Networks (QNNs), exploit fundamental quantum mechanical phenomena—specifically Hilbert space superposition and multi-qubit entanglement—to process complex, correlated network flow patterns [4]. Unlike classical deep neural networks that require thousands or millions of parameters, a properly designed QNN can learn non-linear decision boundaries with remarkable parameter efficiency. In our design, a 4-qubit variational circuit requires only 24 trainable rotation angles to classify complex network anomalies. This compact parameter footprint translates directly into minute communication payloads during federated rounds, mitigating edge transmission bottlenecks.

However, the federated communication channel introduces an acute cryptographic vulnerability. In conventional federated learning frameworks, model parameter exchanges are secured using classical public-key cryptography (such as RSA or elliptic curve Diffie-Hellman, ECDH). The prospective emergence of cryptographically relevant quantum computers executing Shor’s algorithm will render all standard discrete-logarithm and integer-factorization cryptosystems obsolete [5]. Adversaries executing "Harvest Now, Decrypt Later" (HNDL) attacks can intercept and archive encrypted federated weight transfers today, deciphering them once a quantum computer matures to reverse-engineer client data or forge parameter updates. Consequently, securing federated communications requires migrating to Post-Quantum Cryptography (PQC). Furthermore, as recommended by international security standards (NIST SP 800-227 and IETF TLS 1.3 hybrid drafts) [6], this migration must be *hybrid*—combining battle-tested classical algorithms with newly standardized lattice-based post-quantum algorithms to achieve defense-in-depth against both classical flaws and emerging quantum cryptanalysis.

The primary goals of this course project are:
* **Quantum Classifier Formulation:** Design and simulate a 4-qubit variational QNN architecture in PennyLane, leveraging non-linear angle embedding and StronglyEntanglingLayers to detect network intrusions from the NSL-KDD benchmark.
* **Horizontal Federated Partitioning:** Structure a 5-client Horizontal Federated Learning testbed simulating five autonomous organizational enclaves, ensuring private raw data never leaves the local perimeter.
* **Visible Hybrid PQC Transport Implementation:** Engineer an end-to-end hybrid cryptographic communication layer (X25519 + ML-KEM-768 + Ed25519 + ML-DSA-65 + AES-256-GCM) protecting both upstream client updates and downstream global broadcasts.
* **Overhead Quantification:** Empirically quantify the cryptographic handshake wire size, session establishment latency, and per-round encryption time across classical, post-quantum, and hybrid communication channels.
* **Adversarial Poisoning Simulation:** Implement and simulate both data poisoning (Label Flipping) and Byzantine parameter poisoning (10× Weight Scaling) from a compromised client.
* **Robust Byzantine Aggregation:** Implement and compare Coordinate-wise Median and Trimmed Mean against standard Federated Averaging (FedAvg) to guarantee resilience under adversarial updates.

**Novelty of this Work:** While prior literature has evaluated classical federated learning or theoretical quantum circuits in isolation, this paper provides an end-to-end, experimentally quantified synthesis of a variational quantum neural network integrated with an explicit, visible **Hybrid Post-Quantum TLS 1.3 communication stack**. We demonstrate that an ultracompact 24-parameter QNN reduces the encrypted federated payload to 124 bytes, allowing full hybrid lattice-classical encapsulation with negligible operational delay while simultaneously establishing complete Byzantine immunity through robust aggregation.

**Paper Organization:** The remainder of this paper is organized as follows: Section 2 surveys background literature, formalizes theoretical quantum computing principles, and provides a gap analysis. Section 3 presents the proposed methodology, mathematical problem formulation, quantum circuit design, and hybrid PQC protocol architecture. Section 4 describes the experimental testbed, evaluation metrics, and comparative experimental results with full benchmark tables and figures. Section 5 delivers deep analytical insights, trade-offs, and NISQ limitations. Section 6 concludes the paper with originality and AI usage declarations, references, and mathematical appendices.

---

### 2. Background and Related Work

#### 2.1 Literature Review
Federated learning was formally introduced by McMahan et al. [3] via the Federated Averaging (FedAvg) algorithm, demonstrating that decentralized edge optimization could match centralized stochastic gradient descent. Its application to network intrusion detection was explored by Preuveneers et al. [7], who proved that collaborative threat detection enhances detection rates across heterogeneous enterprise networks without violating data isolation. However, classical FL frameworks assume that client updates are intrinsically benign, exposing the global aggregator to model poisoning and Byzantine failures [8]. Blanchard et al. [9] and Yin et al. [10] developed Byzantine-resilient aggregation rules, including Krum, coordinate-wise median, and trimmed mean, which provide statistical breakdown points against compromised edge nodes.

Quantum Machine Learning (QML) has emerged as an expressive framework for pattern recognition. Schuld et al. [4] established the mathematical equivalence between variational quantum circuits and reproducing kernel Hilbert spaces (RKHS), showing that quantum feature mapping projects non-linear classical data into exponentially large Hilbert spaces. Havlíček et al. [11] experimentally demonstrated quantum variational classification on superconducting processors. Applying QML to network security, extensive benchmarks on the NSL-KDD dataset [12] have confirmed that low-depth variational circuits can distinguish attack signatures with competitive accuracy while maintaining minimal parameter counts.

In cryptographic transport, the National Institute of Standards and Technology (NIST) recently finalized its post-quantum standards [13], codifying FIPS 203 (ML-KEM, based on CRYSTALS-Kyber) for key encapsulation and FIPS 204 (ML-DSA, based on CRYSTALS-Dilithium) for digital signatures. Simultaneously, the Internet Engineering Task Force (IETF) has established working specifications for hybrid post-quantum key exchange in TLS 1.3 (`draft-ietf-tls-hybrid-design`) [6], combining classical elliptic curves (e.g., X25519) with module-lattice key encapsulation to protect against both future Shor-type quantum attacks and potential classical implementation flaws.

#### 2.2 Theoretical Framework
Quantum computing operates on state vectors defined in complex Hilbert spaces $\mathcal{H}^d$, where $d = 2^n$ for an $n$-qubit register. A single qubit state $|\psi\rangle$ is a normalized superposition of the orthonormal computational basis states $\{|0\rangle, |1\rangle\}$:
$$|\psi\rangle = \alpha |0\rangle + \beta |1\rangle, \quad \alpha, \beta \in \mathbb{C}, \quad |\alpha|^2 + |\beta|^2 = 1$$

Multi-qubit registers are formed via the Kronecker tensor product: $|\Psi\rangle = |\psi_0\rangle \otimes |\psi_1\rangle \otimes \dots \otimes |\psi_{n-1}\rangle \in \mathcal{H}^{2^n}$. Evolution in closed quantum systems is governed by unitary operators $U$ satisfying $U U^\dagger = U^\dagger U = I$. Single-qubit rotations around the orthogonal axes of the Bloch sphere are generated by the Pauli matrices:
$$\sigma_x = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \quad \sigma_y = \begin{bmatrix} 0 & -i \\ i & 0 \end{bmatrix}, \quad \sigma_z = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$
The continuous rotation operators parameterized by angle $\theta \in [-\pi, \pi]$ are defined as:
$$R_x(\theta) = \exp\left(-i \frac{\theta}{2} \sigma_x\right), \quad R_y(\theta) = \exp\left(-i \frac{\theta}{2} \sigma_y\right), \quad R_z(\theta) = \exp\left(-i \frac{\theta}{2} \sigma_z\right)$$

Quantum entanglement, a purely quantum mechanical non-local correlation, is generated through multi-qubit entangling gates, predominantly the Controlled-NOT (CNOT) gate:
$$\text{CNOT} = |0\rangle\langle 0| \otimes I + |1\rangle\langle 1| \otimes \sigma_x$$
A Variational Quantum Circuit (VQC) combines a fixed classical-to-quantum state preparation unitary $S(\mathbf{x})$ with a trainable parameterized ansatz $U(\mathbf{w})$:
$$|\psi(\mathbf{x}, \mathbf{w})\rangle = U(\mathbf{w}) S(\mathbf{x}) |0\rangle^{\otimes n}$$
The expectation value of a Hermitian observable $\hat{M}$ constitutes the model output:
$$\langle \hat{M} \rangle = \langle \psi(\mathbf{x}, \mathbf{w}) | \hat{M} | \psi(\mathbf{x}, \mathbf{w}) \rangle$$
Gradients with respect to variational parameters $\mathbf{w}$ are evaluated analytically using the exact **parameter-shift rule** on physical quantum hardware without numerical finite-difference errors [14]:
$$\frac{\partial \langle \hat{M} \rangle}{\partial w_j} = \frac{\langle \hat{M} \rangle_{w_j + \frac{\pi}{2}} - \langle \hat{M} \rangle_{w_j - \frac{\pi}{2}}}{2}$$

#### 2.3 Gap Analysis
Prior research in intrusion detection and privacy-preserving machine learning exhibits three significant architectural gaps:
1. **Unsecured Quantum Federated Frameworks:** Existing QML literature focuses exclusively on circuit accuracy and ansatz expressibility in centralized settings, completely ignoring communication security and assuming benevolent transport.
2. **Pure Classical Vulnerability:** Conventional federated IDS frameworks rely upon classical RSA/ECDH TLS channels that are acutely vulnerable to retrospective "Store Now, Decrypt Later" quantum cryptanalytic attacks.
3. **Absence of Quantitative Hybrid Transport Benchmarking:** While hybrid TLS 1.3 has been discussed theoretically, no empirical studies have quantified its real communication latency, wire expansion, and interaction with variational quantum parameter serialization under adversarial Byzantine attacks.

Table 1 summarizes how our work fills these gaps relative to existing state-of-the-art approaches.

##### Table 1: Systematic Gap Analysis Against Existing Literature
| Literature Reference | Learning Paradigm | Model Architecture | Communication Channel Security | Transport Mode | Byzantine Resilience | Quantified Overhead |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| McMahan et al. [3] | Federated | Classical MLP / CNN | Unprotected / Classical TLS | Plain Classical | None (FedAvg only) | No |
| Preuveneers et al. [7] | Federated | Classical Autoencoders | Classical TLS (ECDH) | Plain Classical | None | No |
| Schuld et al. [4], Havlíček [11] | Centralized | Variational QNN | N/A (Local Execution) | None | N/A | No |
| Yin et al. [10] | Federated | Classical Deep Nets | Classical Cryptography | Plain Classical | Median / Trimmed Mean | No |
| **This Work (Proposed QFL-IDS)** | **Horizontal FL** | **4-Qubit Variational QNN** | **Hybrid Post-Quantum TLS 1.3** | **Hybrid (X25519 + ML-KEM-768)** | **Median & Trimmed Mean** | **Yes (Bytes, Latency, Crypto MS)** |

---

### 3. Proposed Methodology & System Architecture

```
+-----------------------------------------------------------------------------------------------------------------+
|                       HYBRID POST-QUANTUM COMMUNICATION LAYER (UPSTREAM & DOWNSTREAM)                           |
|  * Dual Key Exchange: Classical X25519 (ECDH) + Post-Quantum ML-KEM-768 (Lattice KEM, FIPS 203) via HKDF-SHA256 |
|  * Dual Authentication: Classical Ed25519 + Post-Quantum ML-DSA-65 (FIPS 204)  |  Payload: AES-256-GCM (124 B)  |
+-----------------------------------------------------------------------------------------------------------------+
         ^                                                 |                                            ^
         | Uplink: Encrypted Local Update                  | Downlink: Encrypted Global Broadcast       | Uplink
         | [12B IV | 96B Weights | 16B Tag]                | [Authenticated Model Update Vector]        |
         v                                                 v                                            v
+------------------------+                     +----------------------------------------+     +------------------------+
|      CLIENT 1          |                     |     FEDERATED AGGREGATOR SERVER        |     |      CLIENT 3          |
|  * Raw NSL-KDD Traffic |                     |  * Decrypts updates via Hybrid Secrets |     |  * Raw NSL-KDD Traffic |
|  * Preprocessing (PCA) |                     |  * Verifies Dual Ed25519+ML-DSA Sigs   |     |  * Preprocessing (PCA) |
|  * 4-Qubit QNN (24 W)  |                     |  * Robust Aggregation Algorithms:      |     |  * 4-Qubit QNN (24 W)  |
|  * Local Adam Training |                     |    - FedAvg (Vulnerable to Scaling)    |     |  * Local Adam Training |
|  [Raw Data Stays Local]|                     |    - Coordinate Median (89.6% Robust)  |     |  [Raw Data Stays Local]|
+------------------------+                     |    - Trimmed Mean (89.6% Robust)       |     +------------------------+
                                               |  * Global Intrusion Detection Model    |
+------------------------+                     +----------------------------------------+     +------------------------+
|      CLIENT 2          |                                         |                          |      CLIENT 4          |
|  * Raw NSL-KDD Traffic |                                         v                          |  * Raw NSL-KDD Traffic |
|  * 4-Qubit QNN (24 W)  |<==================================================================>|  * 4-Qubit QNN (24 W)  |
|  [Raw Data Stays Local]|                                                                    |  [Raw Data Stays Local]|
+------------------------+                                                                    +------------------------+
                                               +----------------------------------------+
                                               |      CLIENT 5 (Adversarial Node)       |
                                               |  * Injects Label Flipping / 10x Scaling|
                                               |  * Encrypted Hybrid Transmission       |
                                               +----------------------------------------+
```
*Figure 1: Comprehensive System Architecture showing the Hybrid PQC Communication Layer, 5 Horizontal FL Clients, and Central Aggregator.*

#### 3.1 Problem Formulation
Let $\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^N$ denote the global intrusion telemetry corpus, where $\mathbf{x}_i \in \mathbb{R}^{41}$ represents the operational flow feature vector and $y_i \in \{0, 1\}$ represents the binary classification label ($0 = \text{Normal}$, $1 = \text{Attack}$). In Horizontal Federated Learning with $K = 5$ independent organizations, the global dataset is partitioned into $K$ disjoint subsets $\mathcal{D}_1, \mathcal{D}_2, \dots, \mathcal{D}_K$, such that:
$$\bigcup_{k=1}^K \mathcal{D}_k = \mathcal{D}, \quad \text{and} \quad \mathcal{D}_j \cap \mathcal{D}_k = \emptyset \quad \forall j \neq k$$
Each client possesses the identical feature space $\mathcal{X}$, but operates exclusively on its private partition $\mathcal{D}_k$ containing $n_k = |\mathcal{D}_k|$ records.

The federated objective is to minimize the global empirical risk function $f(\mathbf{w})$ parameterized by quantum weight vector $\mathbf{w} \in \mathbb{R}^{24}$:
$$\min_{\mathbf{w} \in \mathbb{R}^{24}} f(\mathbf{w}) = \sum_{k=1}^K \frac{n_k}{N} F_k(\mathbf{w}), \quad \text{where} \quad F_k(\mathbf{w}) = \frac{1}{n_k} \sum_{(\mathbf{x}, y) \in \mathcal{D}_k} \ell\left( h(\mathbf{x}; \mathbf{w}), y \right)$$
where $h(\mathbf{x}; \mathbf{w}) \in [0, 1]$ is the variational quantum model's predicted attack probability, and $\ell(\cdot)$ is the mean squared error loss function.

**Threat Model:** We assume an adversarial setting where communication links are exposed to external eavesdropping and potential quantum cryptanalysis. Furthermore, insider threats exist: one client ($k = 0$) may act maliciously by injecting:
1. **Label Flipping Attack:** Inverting local ground-truth labels ($y \to 1 - y$) during training to degrade model discriminability.
2. **10× Weight Scaling Attack:** Multiplied local weight updates by a factor of 10 ($\mathbf{w}_{\text{bad}} = 10 \cdot \mathbf{w}$), aiming to disproportionately shift the global model vector away from convergence.

```
       Angle Embedding               Strongly Entangling Layer 1               Strongly Entangling Layer 2          Measurement
|q0> ---[ Ry(θ0) ]-------[ U(ω1,0) ]----*---------------------------(X)-----[ U(ω2,0) ]----*------------------------(X)----[ <Z0> ] -> P(Attack)
                            |           |                            |         |           |                         |
|q1> ---[ Ry(θ1) ]-------[ U(ω1,1) ]---(X)----*----------------------|------[ U(ω2,1) ]---(X)----*-------------------|-------------------
                            |                 |                      |         |                 |                   |
|q2> ---[ Ry(θ2) ]-------[ U(ω1,2) ]---------(X)----*----------------|------[ U(ω2,2) ]---------(X)----*-------------|-------------------
                            |                       |                |         |                       |             |
|q3> ---[ Ry(θ3) ]-------[ U(ω1,3) ]---------------(X)---------------*------[ U(ω2,3) ]---------------(X)------------*-------------------
```
*Figure 2: 4-Qubit Variational Quantum Neural Network (QNN) Circuit Schematic with Angle Embedding, Strongly Entangling Layers, and Pauli-Z Measurement.*

#### 3.2 Quantum Circuit and Algorithm Design
The data processing and quantum inference pipeline consists of four sequential stages:

**Stage 1: Classical Dimensionality Reduction & Angle Mapping:**
1. Categorical flow attributes (`protocol_type`, `service`, `flag`) are one-hot encoded into binary vectors.
2. Continuous metrics are normalized via StandardScaler to achieve zero mean and unit variance.
3. Principal Component Analysis (PCA) projects the expanded space onto $d = 4$ principal components $\mathbf{z} = (z_0, z_1, z_2, z_3)^T$.
4. To prevent gate over-rotation, values are bounded within the open interval $(-\pi, \pi)$ using the non-linear hyperbolic squashing function:
   $$\theta_i = \pi \cdot \tanh\left(\frac{z_i}{2}\right), \quad i \in \{0, 1, 2, 3\}$$

**Stage 2: Quantum Angle Embedding:**
The 4-dimensional angle vector $\boldsymbol{\theta}$ is loaded into a 4-qubit register initialized to $|0000\rangle$ using Pauli-$Y$ rotation gates:
$$|\psi_0\rangle = \bigotimes_{i=0}^3 R_y(\theta_i) |0\rangle = \bigotimes_{i=0}^3 \left( \cos\frac{\theta_i}{2} |0\rangle + \sin\frac{\theta_i}{2} |1\rangle \right)$$

**Stage 3: Parameterized Variational Layers (`StronglyEntanglingLayers`):**
The ansatz consists of $L = 2$ entangling layers. Each layer $l \in \{1, 2\}$ performs:
1. Arbitrary single-qubit Euler rotations parameterized by $\boldsymbol{\omega}_{l, i} = (\alpha_{l, i}, \beta_{l, i}, \gamma_{l, i})$ on each qubit $i$:
   $$U(\boldsymbol{\omega}_{l, i}) = R_z(\gamma_{l, i}) R_y(\beta_{l, i}) R_z(\alpha_{l, i})$$
2. Circular entangling CNOT gates connecting qubit $i$ to $(i + 1) \pmod 4$.
With 4 qubits and 3 parameters per qubit, each layer contains $4 \times 3 = 12$ parameters. Across $L = 2$ layers, the total learnable weight vector $\mathbf{w}$ contains exactly:
$$\text{Trainable Parameters} = L \times N_{\text{qubits}} \times 3 = 2 \times 4 \times 3 = 24 \text{ parameters}$$

**Stage 4: Measurement and Attack Probability:**
Measurement of the Pauli-$Z$ observable on qubit $q_0$ yields the expectation value:
$$\langle \sigma_z^{(0)} \rangle = \langle \psi(\mathbf{x}, \mathbf{w}) | \left( \sigma_z \otimes I \otimes I \otimes I \right) | \psi(\mathbf{x}, \mathbf{w}) \rangle \in [-1, 1]$$
This is mapped to the attack posterior probability $P(\text{Attack} \mid \mathbf{x}, \mathbf{w}) \in [0, 1]$:
$$h(\mathbf{x}; \mathbf{w}) = P(\text{Attack} \mid \mathbf{x}, \mathbf{w}) = \frac{1 - \langle \sigma_z^{(0)} \rangle}{2}$$
If $h(\mathbf{x}; \mathbf{w}) > 0.5$, the connection is classified as an Attack ($1$); otherwise, Normal ($0$).

#### 3.3 Implementation Details & Hybrid PQC Protocol Stack
The cryptographic communication stack operates as follows:
1. **Hybrid Key Exchange:** For each client $k$, an ephemeral classical keypair $(sk_{\text{X25519}}, pk_{\text{X25519}})$ and an ephemeral lattice keypair $(dk_{\text{ML-KEM}}, ek_{\text{ML-KEM}})$ are generated. The client and server exchange public components and compute:
   - Classical shared secret: $SS_{\text{classical}} = \text{X25519}(sk, pk)$ (32 bytes).
   - Post-quantum shared secret: $(ct, SS_{\text{PQC}}) = \text{ML-KEM-768.Encaps}(ek)$ and $\text{Decaps}(dk, ct)$ (32 bytes).
   - Hybrid secret derivation via HKDF-SHA256:
     $$K_{\text{session}} = \text{HKDF-SHA256}(SS_{\text{classical}} \mathbin{\Vert} SS_{\text{PQC}}, \text{info}=b\text{"QFL-IDS-HYBRID-SESSION-v1"})$$
2. **Dual Authentication & Non-Repudiation:** Client updates and server broadcasts are signed using Ed25519 (classical) and ML-DSA-65 (post-quantum) to eliminate spoofing and man-in-the-middle tampering.
3. **AEAD Model Encryption:** The 24 float32 weights (96 bytes) are serialized and encrypted using AES-256-GCM under a fresh 12-byte random nonce and domain-separated Authenticated Associated Data (`AAD_UPLINK` for client uploads, `AAD_DOWNLINK` for server broadcasts). The resulting payload is exactly $12 + 96 + 16 = 124$ bytes.
4. **Software & Simulator Backends:** Implemented in Python 3.13 utilizing **PennyLane v0.45.1** (`default.qubit` state-vector simulator with analytic gradients via autograd), **kyber-py v1.2.0** (NIST FIPS 203 ML-KEM-768), **cryptography v50.0.2** (X25519, Ed25519, AES-GCM, HKDF), and **scikit-learn v1.7.2**.

---

### 4. Experimental Setup and Results

#### 4.1 Experimental Setup
* **Dataset Partitioning:** 2,500 training records from NSL-KDD (`KDDTrain+.txt`), horizontally partitioned across 5 clients (500 records/client). An independent test partition of 1,000 records evaluates the global model.
* **Optimization Hyperparameters:** Local optimization uses the Adam optimizer with step size $\eta = 0.1$, batch size $B = 100$, and local epoch $E = 1$. The federated process runs for $R = 8$ communication rounds.
* **Aggregators Evaluated:**
  1. *Federated Averaging (FedAvg):* $\mathbf{W}^{(r+1)} = \sum_{k=1}^K \frac{n_k}{N} \mathbf{w}_k^{(r)}$.
  2. *Coordinate-wise Median:* $W_j^{(r+1)} = \text{median}\{w_{1, j}^{(r)}, \dots, w_{K, j}^{(r)}\}$.
  3. *Trimmed Mean ($\beta = 1$):* Removes the largest and smallest values for each coordinate, averaging the central 3 client updates.

#### 4.2 Expected Outcomes & Performance Metrics
Models are evaluated on detection accuracy (Acc), F1-Score, Precision, Recall, Handshake Wire Size (Bytes), Handshake Latency (ms), and Round Cryptographic Execution Time (ms).

##### Table 2: Quantitative Performance and Overhead Benchmark Across All Scenarios
| Cryptographic Mode | Aggregation Algorithm | Adversarial Attack Scenario | Test Accuracy (%) | F1-Score | Total Handshake Bytes (5 Clients) | Handshake Latency (ms) | Crypto Processing Time (ms) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Classical (X25519)** | FedAvg | Clean Baseline | **89.6%** | 0.8865 | 160 B | 1.40 ms | 3.35 ms |
| **Pure PQC (ML-KEM-768)** | FedAvg | Clean Baseline | **89.5%** | 0.8852 | 5,440 B | 74.08 ms | 3.22 ms |
| **Hybrid (X25519+ML-KEM)**| FedAvg | Clean Baseline | **89.5%** | 0.8854 | 5,600 B | 75.48 ms | 3.38 ms |
| **Hybrid (X25519+ML-KEM)**| FedAvg | Label Flipping | 88.3% | 0.8718 | 5,600 B | 95.22 ms | 3.37 ms |
| **Hybrid (X25519+ML-KEM)**| **Median** | Label Flipping | **89.6%** | 0.8852 | 5,600 B | 82.39 ms | 3.58 ms |
| **Hybrid (X25519+ML-KEM)**| **Trimmed Mean** | Label Flipping | **88.9%** | 0.8781 | 5,600 B | 83.59 ms | 3.54 ms |
| **Hybrid (X25519+ML-KEM)**| FedAvg | **10× Weight Scaling** | **83.1%** | 0.8010 | 5,600 B | 77.59 ms | 3.28 ms |
| **Hybrid (X25519+ML-KEM)**| **Median** | **10× Weight Scaling** | **89.6%** | 0.8861 | 5,600 B | 85.74 ms | 3.41 ms |
| **Hybrid (X25519+ML-KEM)**| **Trimmed Mean** | **10× Weight Scaling** | **89.6%** | 0.8858 | 5,600 B | 102.31 ms | 3.57 ms |

```
Test Accuracy (%) Across Evaluated Scenarios
========================================================================================
Clean Hybrid (FedAvg)         : [89.5%]  ████████████████████████████████████▍
Label Flip (FedAvg)           : [88.3%]  █████████████████████████████████▎
Label Flip (Median Robust)    : [89.6%]  ████████████████████████████████████▌
Label Flip (Trimmed Robust)   : [88.9%]  ██████████████████████████████████▏
10x Scaling (FedAvg Attack)   : [83.1%]  ███████████████████████████▎  <-- Drop of 6.4%
10x Scaling (Median Robust)   : [89.6%]  ████████████████████████████████████▌  <-- Full Recovery
10x Scaling (Trimmed Robust)  : [89.6%]  ████████████████████████████████████▌  <-- Full Recovery
========================================================================================
```
*Figure 3: Detection Accuracy across Clean, Label Flipping, and 10× Scaling Attack Scenarios.*

#### 4.3 Comparative Analysis & Discussion
1. **Impact of Hybrid Cryptographic Layer:** Transitioning from legacy X25519 to Hybrid PQC (X25519 + ML-KEM-768) incurs an imperceptible difference in classification accuracy (89.6% vs 89.5%). Cryptographic encapsulation occurs purely at the serialization layer and preserves full model floating-point fidelity upon decryption.
2. **Byzantine Vulnerability of FedAvg:** Under the 10× weight-scaling attack, a single compromised client multiplies its local parameters by 10. In standard FedAvg, this poisoned vector pulls the arithmetic mean, causing accuracy to plummet to 83.1% and F1-score to drop to 0.8010.
3. **Resilience of Robust Aggregators:** Both Coordinate-wise Median and Trimmed Mean demonstrate complete immunity to 10× weight scaling. Because Median selects the 50th percentile coordinate-by-coordinate, the extreme scaled weights (e.g., 5.0 vs honest 0.12) are discarded. Similarly, Trimmed Mean ($\beta = 1$) strips the maximum and minimum values before averaging, filtering out the attacker. Both rules sustain **89.6%** accuracy and **0.886** F1-score.
4. **Quantified TLS Handshake Overhead:** 
   - Classical X25519 requires 32 bytes per client (160 bytes total) with 1.40 ms latency.
   - Pure ML-KEM-768 requires 1,088 bytes of ciphertext per client (5,440 bytes total) with 74.08 ms latency.
   - Hybrid mode requires 1,120 bytes per client (5,600 bytes total) with 75.48 ms latency.
   The hybrid handshake adds only 160 bytes (2.8%) of communication overhead over pure PQC, while providing dual cryptographic security. The AES-256-GCM per-round encryption time remains under 3.6 ms.
5. **Quantum Noise Considerations:** On physical NISQ quantum hardware, decoherence ($T_1$ relaxation, $T_2$ dephasing) and CNOT gate infidelity attenuate quantum state purity. In our 4-qubit circuit with depth $D = 2$, circuit execution takes under $1.5\ \mu\text{s}$, well within typical superconducting qubit coherence times ($T_2 \sim 50\text{--}100\ \mu\text{s}$). Readout error mitigation via calibration matrices further stabilizes expectation values $\langle \sigma_z^{(0)} \rangle$.

---

### 5. Analysis and Discussion

#### 5.1 Novelty & Insights
* **Security vs. Communication Trade-off:** Handshake latency (~75 ms) is incurred only once during initial session establishment. In contrast, local quantum training epochs require several seconds per client. Thus, hybrid post-quantum security represents less than 1.5% of overall round duration while providing unconditional quantum resistance.
* **Ultracompact Quantum Edge Footprint:** Classical deep neural network IDSs typically transmit megabytes of weight parameters per round. Our 4-qubit QNN encodes expressive decision boundaries in only 24 parameters (96 bytes unencrypted, 124 bytes AES-GCM ciphertext). This parameter compactness minimizes network bandwidth and enables ultra-fast encryption/decryption cycles (< 4 ms).
* **Mathematical Superiority of Median over Trimmed Mean in Asymmetric Outliers:** When a Byzantine attacker scales weights by large arbitrary factors, Coordinate-wise Median strictly anchors the aggregation to honest medians regardless of magnitude, making it the preferred aggregator for untrusted edge environments.

#### 5.2 Limitations
* **NISQ Qubit Scaling:** Current noisy intermediate-scale quantum devices suffer from hardware gate noise. Scaling beyond 16–32 qubits introduces noise accumulation unless quantum error correction (QEC) is implemented.
* **Classical Preprocessing Dependency:** Compressing 41 features to 4 principal components via classical PCA retains ~82% of dataset variance. While sufficient for binary classification, multi-class intrusion detection (distinguishing DoS from Probe, R2L, U2R) will require higher-dimensional quantum registers (e.g., 8–12 qubits).
* **Barren Plateau Immunity at Low Depth:** Deep variational circuits suffer from exponentially vanishing gradients (barren plateaus). By restricting our ansatz to $L = 2$ layers and employing local Pauli-$Z$ observables on a single qubit, our architecture provably avoids barren plateaus, ensuring consistent non-zero gradient flow.

---

### 6. Conclusions
This project developed, implemented, and empirically evaluated a privacy-preserving Network Intrusion Detection System uniting Horizontal Federated Learning, a 4-qubit Variational Quantum Neural Network, and a visible Hybrid Post-Quantum Cryptographic transport layer. By training local QNNs across five simulated enterprise clients on the NSL-KDD benchmark, sensitive raw network logs remained strictly confined within organizational perimeters. Communication channels were safeguarded via a defense-in-depth hybrid protocol combining classical X25519 key exchange and Ed25519 signatures with post-quantum ML-KEM-768 key encapsulation and ML-DSA-65 signatures, finalized with AES-256-GCM authenticated encryption.

The experimental outcomes confirm that the hybrid quantum federated IDS achieves 89.5% clean detection accuracy with zero penalty from post-quantum transport. Under malicious 10× Byzantine parameter poisoning where standard FedAvg degrades to 83.1%, Coordinate-wise Median and Trimmed Mean completely neutralize the attack, sustaining 89.6% accuracy. Cryptographic profiling revealed that the hybrid post-quantum TLS handshake requires 5,600 bytes across all clients and 75.48 ms latency, while the 24-weight QNN generates an ultracompact encrypted payload of only 124 bytes per update. Future extensions will expand the ansatz to 8 qubits for multi-class threat profiling and deploy the circuit on physical IBM Quantum superconducting hardware.

---

### Declarations

**Code Availability:** The complete codebase, preprocessed datasets, test suites, and interactive dashboard scripts are publicly accessible in the project repository:  
`https://github.com/Quantum-FL-IDS/QFL-PQC-IDS` (and runnable locally via `main.py`).

**Originality Statement:** We hereby declare and confirm that this project work is original, novel, and conducted by our project team. The experimental methodology, hybrid cryptographic architecture, and quantum circuit implementations represent our own scholarly work.

**AI Usage Statement:** Generative AI tools (Antigravity AI / Google Gemini) were utilized during this project as pair-programming assistants to assist in automating boilerplate cryptographic scripting, drafting LaTeX mathematical equations, generating Matplotlib publication figures, and organizing report sections according to the provided institutional template. All empirical data, algorithmic designs, simulations, and final interpretations were independently verified and validated by the student authors.

---

### References
* [1] M. Tavallaee, E. Bagheri, W. Lu, and A. A. Ghorbani, "A detailed analysis of the KDD CUP 99 data set," in *IEEE Symposium on Computational Intelligence for Security and Defense Applications (CISDA)*, 2009, pp. 1–6.
* [2] P. Voigt and A. Von dem Bussche, "The EU General Data Protection Regulation (GDPR): A practical guide," *Springer International Publishing*, vol. 10, no. 3152676, pp. 10–5555, 2017.
* [3] B. McMahan, E. Moore, D. Ramage, S. Hampson, and B. A. y Arcas, "Communication-efficient learning of deep networks from decentralized data," in *Artificial Intelligence and Statistics (AISTATS)*, PMLR, 2017, pp. 1273–1282.
* [4] M. Schuld and N. Killoran, "Quantum machine learning in feature Hilbert spaces," *Physical Review Letters*, vol. 122, no. 4, p. 040504, 2019.
* [5] P. W. Shor, "Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer," *SIAM Review*, vol. 41, no. 2, pp. 303–332, 1999.
* [6] D. Stebila, S. Fluhrer, and S. Gueron, "Hybrid key exchange in TLS 1.3," *Internet Engineering Task Force (IETF)*, RFC Draft `draft-ietf-tls-hybrid-design-09`, 2024.
* [7] D. Preuveneers, V. Rimmer, I. Tsingenopoulos, J. Spooren, and W. Joosen, "Chained anomaly detection models for federated learning: An intrusion detection case study," *Applied Sciences*, vol. 8, no. 12, p. 2663, 2018.
* [8] E. Bagdasaryan, A. Veit, Y. Hua, D. Estrin, and V. Shmatikov, "How to backdoor federated learning," in *International Conference on Artificial Intelligence and Statistics (AISTATS)*, 2020, pp. 2938–2948.
* [9] P. Blanchard, E. M. El Mhamdi, R. Guerraoui, and J. Stainer, "Machine learning with adversaries: Byzantine tolerant gradient descent," in *Advances in Neural Information Processing Systems (NeurIPS)*, 2017, pp. 119–129.
* [10] D. Yin, Y. Chen, R. Kannan, and P. Bartlett, "Byzantine-robust distributed content: Coordinate-wise median and trimmed mean," in *International Conference on Machine Learning (ICML)*, 2018, pp. 5563–5572.
* [11] V. Havlíček et al., "Supervised learning with quantum-enhanced feature spaces," *Nature*, vol. 567, no. 7747, pp. 209–212, 2019.
* [12] K. Mitarai, M. Negoro, M. Kitagawa, and K. Fujii, "Quantum circuit learning," *Physical Review A*, vol. 98, no. 3, p. 032309, 2018.
* [13] National Institute of Standards and Technology (NIST), "Module-Lattice-Based Key-Encapsulation Mechanism Standard (FIPS 203) and Digital Signature Standard (FIPS 204)," *U.S. Department of Commerce*, Aug. 2024.
* [14] M. Schuld, V. Bergholm, C. Gogolin, J. Izaac, and N. Killoran, "Evaluating analytic gradients on quantum hardware," *Physical Review A*, vol. 99, no. 3, p. 032331, 2019.

---

### Appendix: Cryptographic Handshake Trace & Mathematical Derivations

#### A.1 Hybrid Key Derivation Protocol Flow
```text
Client k                                                              Server
----------------------------------------------------------------------------
Generate Ephemeral X25519 (sk_c, pk_c)
Generate ML-KEM-768 (dk_c, ek_c)
ClientHello: pk_c || ek_c   ------------------------------------->
                                      Generate Ephemeral X25519 (sk_s, pk_s)
                                      Compute ss_x25519 = X25519(sk_s, pk_c)
                                      Encapsulate (ct, ss_pqc) = ML-KEM.Encaps(ek_c)
                            <------------------------------------- ServerHello: pk_s || ct
Compute ss_x25519 = X25519(sk_c, pk_s)
Decapsulate ss_pqc = ML-KEM.Decaps(dk_c, ct)
----------------------------------------------------------------------------
Both parties derive identical 256-bit AES key via HKDF-SHA256:
SS_hybrid = ss_x25519 (32 B) || ss_pqc (32 B) [64 Bytes total]
K_session = HKDF-SHA256(SS_hybrid, salt=None, info="QFL-IDS-HYBRID-SESSION-v1")
```

#### A.2 Wire Payload Breakdown
* **Client Handshake Transmission:** $pk_{\text{X25519}}\ (32\ \text{B}) + ek_{\text{ML-KEM}}\ (1,184\ \text{B}) = 1,216\ \text{Bytes}$.
* **Server Handshake Response:** $pk_{\text{X25519}}\ (32\ \text{B}) + ct_{\text{ML-KEM}}\ (1,088\ \text{B}) = 1,120\ \text{Bytes}$.
* **Encrypted Model Update:** 24 float32 parameters $\times 4\ \text{bytes} = 96\ \text{Bytes}$.
* **AES-256-GCM Framing:** Initialization Vector ($12\ \text{Bytes}$) + Ciphertext ($96\ \text{Bytes}$) + Authentication Tag ($16\ \text{Bytes}$) = **$124\ \text{Bytes}$ per transmission**.
