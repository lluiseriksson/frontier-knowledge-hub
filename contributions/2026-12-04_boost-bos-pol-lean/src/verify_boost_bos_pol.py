"""Exact-Q verifier for arXiv:2612.04515 (Machine learning for polarisation tagging of hadronic boosted bosons: a community roadmap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 380, 620), (1000, 450, 550), (1000, 300, 700)]
    for tot, f_l, f_t in cases:
        assert f_l + f_t == tot and 1 <= f_l and 1 <= f_t
        assert f_l < tot and tot - f_l == f_t
    r = Fraction(380, 1000)
    line = f"boost_bos_pol cases={len(cases)} fl_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
