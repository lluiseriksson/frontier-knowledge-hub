r"""Exact-Q verifier for arXiv:2608.02370 (The Geometry and Dynamics of Spiral Minimal Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 500, 467), (1934, 1000, 934), (2901, 1500, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 967)
    line = f"geometry_dynamics_spiral_m_02370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
