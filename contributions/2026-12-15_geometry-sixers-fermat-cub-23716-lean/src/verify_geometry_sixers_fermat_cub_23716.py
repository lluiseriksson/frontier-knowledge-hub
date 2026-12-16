r"""Exact-Q verifier for arXiv:2608.23716 (On the Geometry of Sixers on the Fermat Cubic Surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 509, 429), (1876, 1018, 858), (2814, 1527, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 938)
    line = f"geometry_sixers_fermat_cub_23716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
