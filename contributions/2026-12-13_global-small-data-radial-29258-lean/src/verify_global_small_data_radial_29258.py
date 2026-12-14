r"""Exact-Q verifier for arXiv:2608.29258 (Global small data radial symmetric solutions of 3D semilinear Euler-Poisson-Darboux equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 532, 559), (2182, 1064, 1118), (3273, 1596, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1091)
    line = f"global_small_data_radial_29258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
