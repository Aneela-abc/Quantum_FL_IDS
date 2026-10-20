from pathlib import Path
import subprocess, sys

ROOT = Path(__file__).resolve().parent

print("="*65)
print(" QUANTUM FEDERATED LEARNING FOR NETWORK INTRUSION DETECTION")
print(" Hybrid Post-Quantum (X25519 + ML-KEM-768) + Robust Aggregation")
print("="*65)
print("1) Fast Verification / Demo (Hybrid PQC + Robust Aggregation Surrogate)")
print("2) Real PennyLane QNN + Hybrid PQC Experiment (NSL-KDD Dataset)")
print("3) Build Interactive Results Dashboard (HTML)")
print("4) Generate Publication Figures (PNG & SVG plots and architecture)")
print("5) Run Core Unit Tests")
print("="*65)

choice = input("Select an option (1-5): ").strip()
scripts = {
    '1': 'experiments/run_demo.py',
    '2': 'experiments/run_real_qnn.py',
    '3': 'dashboard/generate_dashboard.py',
    '4': 'results/generate_diagrams.py',
    '5': 'tests/test_core.py'
}

script = scripts.get(choice)
if script:
    subprocess.run([sys.executable, str(ROOT / script)], check=False)
    if choice == '4':
        subprocess.run([sys.executable, str(ROOT / 'results/generate_plots.py')], check=False)
else:
    print("Invalid choice. Please run again and select 1, 2, 3, 4, or 5.")
