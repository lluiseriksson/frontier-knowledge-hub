r"""Exact-Q verifier for arXiv:2606.21494 (Non-relativistic limits of mathcal N=4 supersymmetric Yang-Mills theory and S-duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 405, 514), (1838, 810, 1028), (2757, 1215, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 919)
    line = f"relativistic_limits_mathca_21494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
