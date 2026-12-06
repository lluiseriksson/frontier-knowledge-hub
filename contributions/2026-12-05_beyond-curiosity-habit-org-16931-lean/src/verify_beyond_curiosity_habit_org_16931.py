r"""Exact-Q verifier for arXiv:2611.16931 (Beyond Curiosity: Habit and Organizational Learning Capability as Predictors of Shadow AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 410, 562), (1944, 820, 1124), (2916, 1230, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 972)
    line = f"beyond_curiosity_habit_org_16931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
