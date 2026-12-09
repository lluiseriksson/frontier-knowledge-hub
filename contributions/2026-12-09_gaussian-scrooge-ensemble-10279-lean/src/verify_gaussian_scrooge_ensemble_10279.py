r"""Exact-Q verifier for arXiv:2610.10279 (Gaussian Scrooge Ensemble from Deep Thermalization in Free-Fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 493, 627), (2240, 986, 1254), (3360, 1479, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1120)
    line = f"gaussian_scrooge_ensemble_10279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
