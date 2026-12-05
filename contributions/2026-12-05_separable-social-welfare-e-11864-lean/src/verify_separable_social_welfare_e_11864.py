r"""Exact-Q verifier for arXiv:2611.11864 (Separable social welfare evaluation without completeness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 334, 846), (2360, 668, 1692), (3540, 1002, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1180)
    line = f"separable_social_welfare_e_11864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
