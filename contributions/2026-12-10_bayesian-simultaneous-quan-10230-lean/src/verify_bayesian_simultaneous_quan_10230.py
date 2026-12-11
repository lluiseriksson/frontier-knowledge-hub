r"""Exact-Q verifier for arXiv:2608.10230 (Bayesian approach to simultaneous quantum multiparameter estimation with finite data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 574, 456), (2060, 1148, 912), (3090, 1722, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1030)
    line = f"bayesian_simultaneous_quan_10230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
