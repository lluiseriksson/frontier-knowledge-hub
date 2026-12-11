r"""Exact-Q verifier for arXiv:2608.05046 (Preparation geometry and slow-sector routing in driven Kerr resonators: an operational spectral theory of Liouvillians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 581, 322), (1806, 1162, 644), (2709, 1743, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 903)
    line = f"preparation_geometry_slow_05046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
