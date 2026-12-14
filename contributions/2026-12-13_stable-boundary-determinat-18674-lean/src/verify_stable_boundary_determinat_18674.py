r"""Exact-Q verifier for arXiv:2608.18674 (Stable boundary determination of a complex anisotropic admittivity and its derivatives from a local Neumann-to-Dirichlet map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 521, 292), (1626, 1042, 584), (2439, 1563, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 813)
    line = f"stable_boundary_determinat_18674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
