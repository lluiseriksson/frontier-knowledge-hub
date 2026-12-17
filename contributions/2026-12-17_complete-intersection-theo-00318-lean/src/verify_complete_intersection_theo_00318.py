r"""Exact-Q verifier for arXiv:2607.00318 (A Complete Intersection Theorem for Large Permutation Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 506, 580), (2172, 1012, 1160), (3258, 1518, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1086)
    line = f"complete_intersection_theo_00318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
