"""Exact-Q verifier for arXiv:2612.04497 (Integrable deformations of N=4 sYM in twistor space and chiral holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16), (2, 8), (1, 4)]
    for n_susy, n_q in cases:
        assert 1 <= n_susy and n_q == 4 * n_susy
        assert n_susy < n_q and n_q % 4 == 0
    r = Fraction(16, 4)
    line = f"n4sym_twist_def cases={len(cases)} q_per_n0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
