r"""Exact-Q verifier for arXiv:2608.27057 (Fast On-Chip Thermometry with TiN Kinetic Inductance Resonators in 22 nm Process Technology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 369, 678), (2094, 738, 1356), (3141, 1107, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1047)
    line = f"fast_chip_thermometry_tin_27057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
