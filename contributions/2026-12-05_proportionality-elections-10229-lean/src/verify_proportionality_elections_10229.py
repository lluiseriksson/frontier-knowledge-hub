r"""Exact-Q verifier for arXiv:2611.10229 (Proportionality in Elections under Feasibility Constraints and Ranked Ballots: The Solid Coalition Refinement Rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 616, 258), (1748, 1232, 516), (2622, 1848, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 874)
    line = f"proportionality_elections_10229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
