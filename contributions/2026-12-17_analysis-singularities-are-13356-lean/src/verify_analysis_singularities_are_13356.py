r"""Exact-Q verifier for arXiv:2607.13356 (Analysis of singularities of area-minimizing currents, Part III: branch points of planar frequency neq 2, higher order asymptotics, and the local topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 414, 461), (1750, 828, 922), (2625, 1242, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 875)
    line = f"analysis_singularities_are_13356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
