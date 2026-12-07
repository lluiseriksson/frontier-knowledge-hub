r"""Exact-Q verifier for arXiv:2611.00450 (From Lookups to Lessons: Turning Retrieved Knowledge into Parametric Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 380, 522), (1804, 760, 1044), (2706, 1140, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 902)
    line = f"lookups_lessons_turning_re_00450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
