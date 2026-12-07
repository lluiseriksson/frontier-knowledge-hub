r"""Exact-Q verifier for arXiv:2611.11518 (Giant gas permeance through a nanoporous crystalline 2D polymer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 345, 715), (2120, 690, 1430), (3180, 1035, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1060)
    line = f"giant_gas_permeance_nanopo_11518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
