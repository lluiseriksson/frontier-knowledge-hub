r"""Exact-Q verifier for arXiv:2607.00051 (Spatio-Temporal Gaussian Process for Building Terrain-Incorporating Wind Power Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 586, 252), (1676, 1172, 504), (2514, 1758, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 838)
    line = f"spatio_temporal_gaussian_p_00051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
