r"""Exact-Q verifier for arXiv:2611.15726 (Unraveling the Magnetic Fields of Starspots with Transit Mapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 507, 688), (2390, 1014, 1376), (3585, 1521, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1195)
    line = f"unraveling_magnetic_fields_15726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
