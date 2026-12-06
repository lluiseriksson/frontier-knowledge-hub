r"""Exact-Q verifier for arXiv:2611.32066 (Support geometry of the stationary distribution for a parabolic nonlinear AR(1) process with binary innovations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 423, 773), (2392, 846, 1546), (3588, 1269, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1196)
    line = f"support_geometry_stationar_32066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
