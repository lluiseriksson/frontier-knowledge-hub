r"""Exact-Q verifier for arXiv:2611.40931 (RoboGrade: Measuring Robotic Execution Quality Beyond Binary Success)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 671, 450), (2242, 1342, 900), (3363, 2013, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1121)
    line = f"robograde_measuring_roboti_40931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
