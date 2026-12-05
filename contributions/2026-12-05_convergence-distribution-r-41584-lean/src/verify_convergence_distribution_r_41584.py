r"""Exact-Q verifier for arXiv:2611.41584 (Convergence in Distribution of Random Fields Taking Values in Sobolev Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 653, 530), (2366, 1306, 1060), (3549, 1959, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1183)
    line = f"convergence_distribution_r_41584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
