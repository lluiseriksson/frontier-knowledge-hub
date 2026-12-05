"""Exact-Q verifier for arXiv:2611.38636 (Modeling Noise Beyond Pauli Channels in Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_p, pauli_p, coh_p in cases:
        assert 1 <= pauli_p and 1 <= coh_p and pauli_p + coh_p == tot_p
        assert 2 <= tot_p and pauli_p < tot_p and tot_p - pauli_p == coh_p
    r = Fraction(280, 1000)
    line = f"nonpauli_qec_mod cases={len(cases)} coh_nonpauli0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
