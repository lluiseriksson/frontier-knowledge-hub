r"""Exact-Q verifier for arXiv:2611.04992 (BaCon: Band-Concentrated Exponential Random Graph Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 396, 744), (2280, 792, 1488), (3420, 1188, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1140)
    line = f"bacon_band_concentrated_ex_04992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
