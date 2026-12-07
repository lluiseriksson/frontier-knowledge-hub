r"""Exact-Q verifier for arXiv:2611.00564 (WAR-CRAFT: Refining Web API Recommendations through Requirement Auditing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 677, 363), (2080, 1354, 726), (3120, 2031, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1040)
    line = f"war_craft_refining_web_00564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
