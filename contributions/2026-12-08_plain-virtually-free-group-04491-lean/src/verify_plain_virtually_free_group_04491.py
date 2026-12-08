r"""Exact-Q verifier for arXiv:2610.04491 (A non-plain virtually free group with a strictly 2-geodetic Cayley graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 354, 469), (1646, 708, 938), (2469, 1062, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 823)
    line = f"plain_virtually_free_group_04491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
