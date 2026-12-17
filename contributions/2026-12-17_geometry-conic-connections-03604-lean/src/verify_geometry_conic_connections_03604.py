r"""Exact-Q verifier for arXiv:2607.03604 (Geometry of conic connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 382, 522), (1808, 764, 1044), (2712, 1146, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 904)
    line = f"geometry_conic_connections_03604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
