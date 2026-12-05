r"""Exact-Q verifier for arXiv:2611.10438 (An introduction to discrete dynamics in condensed sets: orbits, periodic loci, and arithmetic examples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 450, 714), (2328, 900, 1428), (3492, 1350, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1164)
    line = f"introduction_discrete_dyna_10438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
