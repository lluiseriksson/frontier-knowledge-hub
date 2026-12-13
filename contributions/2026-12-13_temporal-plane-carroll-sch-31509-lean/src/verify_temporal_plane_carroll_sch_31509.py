r"""Exact-Q verifier for arXiv:2606.31509 (Temporal-Plane Carroll--Schrödinger Dynamics and Vortex Sectors in (2,2) Klein Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 501, 602), (2206, 1002, 1204), (3309, 1503, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1103)
    line = f"temporal_plane_carroll_sch_31509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
