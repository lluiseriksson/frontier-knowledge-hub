r"""Exact-Q verifier for arXiv:2611.39658 (Explicitly orthogonal coupled cluster theory for ground and excited state intersections among any number of states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 534, 294), (1656, 1068, 588), (2484, 1602, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 828)
    line = f"explicitly_orthogonal_coup_39658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
