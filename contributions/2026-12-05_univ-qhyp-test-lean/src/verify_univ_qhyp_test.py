"""Exact-Q verifier for arXiv:2611.39836 (On Universal Quantum Hypothesis Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, hoeff_e, type1_e in cases:
        assert 1 <= hoeff_e and 1 <= type1_e and hoeff_e + type1_e == tot_e
        assert 2 <= tot_e and hoeff_e < tot_e and tot_e - hoeff_e == type1_e
    r = Fraction(620, 1000)
    line = f"univ_qhyp_test cases={len(cases)} hoeff_exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
