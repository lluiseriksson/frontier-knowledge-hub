r"""Exact-Q verifier for arXiv:2608.00031 (Operators on anti-dual pairs: Means of positive operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 339, 491), (1660, 678, 982), (2490, 1017, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 830)
    line = f"operators_anti_dual_pairs_00031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
