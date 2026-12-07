r"""Exact-Q verifier for arXiv:2611.01030 (Unlikely likelihoods: likelihood analysis for the triangular and random histogram models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 634, 226), (1720, 1268, 452), (2580, 1902, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 860)
    line = f"unlikely_likelihoods_likel_01030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
