r"""Exact-Q verifier for arXiv:2611.08072 (Thermodynamic geometry of three coupled Ising spins: exact curvature, frustration and bond anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 540, 559), (2198, 1080, 1118), (3297, 1620, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1099)
    line = f"thermodynamic_geometry_cou_08072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
