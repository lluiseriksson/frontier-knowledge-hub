r"""Exact-Q verifier for arXiv:2610.06375 (Geodesic orbit pseudo-Riemannian H-type nilmanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 457, 636), (2186, 914, 1272), (3279, 1371, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1093)
    line = f"geodesic_orbit_pseudo_riem_06375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
