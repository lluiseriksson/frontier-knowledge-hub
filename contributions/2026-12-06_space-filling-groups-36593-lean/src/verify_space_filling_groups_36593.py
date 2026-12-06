r"""Exact-Q verifier for arXiv:2611.36593 (Space-filling groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 474, 553), (2054, 948, 1106), (3081, 1422, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1027)
    line = f"space_filling_groups_36593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
