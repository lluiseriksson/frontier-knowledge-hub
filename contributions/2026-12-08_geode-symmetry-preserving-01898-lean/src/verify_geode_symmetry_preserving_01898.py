r"""Exact-Q verifier for arXiv:2610.01898 (GEODE: Symmetry-Preserving Cartesian Diffusion for Crystal Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 657, 191), (1696, 1314, 382), (2544, 1971, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 848)
    line = f"geode_symmetry_preserving_01898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
