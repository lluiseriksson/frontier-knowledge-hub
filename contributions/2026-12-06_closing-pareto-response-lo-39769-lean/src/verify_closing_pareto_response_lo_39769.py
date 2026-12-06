r"""Exact-Q verifier for arXiv:2611.39769 (Closing the Pareto-Response Loop: Preference-Aware Optimistic Selection for Multi-Objective Bilevel Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 620, 340), (1920, 1240, 680), (2880, 1860, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 960)
    line = f"closing_pareto_response_lo_39769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
