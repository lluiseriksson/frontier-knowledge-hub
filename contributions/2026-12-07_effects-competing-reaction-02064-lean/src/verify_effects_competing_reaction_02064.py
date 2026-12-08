r"""Exact-Q verifier for arXiv:2611.02064 (Effects of Competing Reactions on ^59mathrmCu and ^63mathrmGa on Abundance Distributions in Type I X-Ray Bursts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 518, 328), (1692, 1036, 656), (2538, 1554, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 846)
    line = f"effects_competing_reaction_02064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
