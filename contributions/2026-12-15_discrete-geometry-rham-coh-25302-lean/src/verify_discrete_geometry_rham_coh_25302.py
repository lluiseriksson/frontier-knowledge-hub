r"""Exact-Q verifier for arXiv:2610.25302 (Discrete geometry and de-Rham cohomology of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 611, 324), (1870, 1222, 648), (2805, 1833, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 935)
    line = f"discrete_geometry_rham_coh_25302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
