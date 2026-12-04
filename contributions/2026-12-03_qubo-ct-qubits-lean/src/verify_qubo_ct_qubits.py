"""Exact-Q audit for arXiv:2612.03117 (Ao Wang, Yikuang Yuluo, Yujie Liu, Shuangyang Zhong, Shaoyu Wang, Haijun Yu):
High-Resolution and High-Precision CT Reconstruction Using Quantum Annealing under a Limited Qubit Budget:
exact integer verification of QUBO CT pixel-bit qubit budget b * N_pix <= Q_max:
under a fixed hardware qubit budget Q_max, increasing per-pixel bit precision (b1 < b2) for fixed
N_pix > 0 strictly consumes more qubits (b1 * N_pix < b2 * N_pix) and lowers spare qubits!"""
import hashlib

def main():
    checks = []
    Qmax, Npix = 5000, 500
    for b1, b2 in ((2, 4), (4, 8), (3, 10)):
        assert b1 * Npix < b2 * Npix <= Qmax
        assert Qmax - b2 * Npix < Qmax - b1 * Npix
    checks.append("qubo_ct_qubits:precision_budget_cap=3/3")
    payload = "|".join(checks)
    print("QUBO_CT_QUBITS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
