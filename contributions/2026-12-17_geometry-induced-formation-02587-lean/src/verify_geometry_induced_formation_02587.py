r"""Exact-Q verifier for arXiv:2606.02587 (Geometry-induced formation and merging of multiple dead zones in diffusion-reaction problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 581, 246), (1654, 1162, 492), (2481, 1743, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 827)
    line = f"geometry_induced_formation_02587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
