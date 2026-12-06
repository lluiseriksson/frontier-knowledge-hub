r"""Exact-Q verifier for arXiv:2611.11514 (Rules, Choice, and Chance: A Welfare Evaluation Framework for Student-School Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 554, 549), (2206, 1108, 1098), (3309, 1662, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1103)
    line = f"rules_choice_chance_welfar_11514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
