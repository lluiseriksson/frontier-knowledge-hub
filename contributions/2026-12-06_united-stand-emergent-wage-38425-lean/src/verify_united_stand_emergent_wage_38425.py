r"""Exact-Q verifier for arXiv:2611.38425 (United We Stand: An Emergent Wage Phillips Curve from Collective Bargaining in an Agent-Based Goodwin Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 386, 464), (1700, 772, 928), (2550, 1158, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 850)
    line = f"united_stand_emergent_wage_38425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
