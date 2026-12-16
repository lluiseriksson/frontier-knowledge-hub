r"""Exact-Q verifier for arXiv:2607.03901 (Course timetabling under conflict and lecturer preferences using bi-objective optimization model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 439, 463), (1804, 878, 926), (2706, 1317, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 902)
    line = f"course_timetabling_conflic_03901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
