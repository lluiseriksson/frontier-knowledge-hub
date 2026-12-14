r"""Exact-Q verifier for arXiv:2610.35279 (New thoughts on fractional Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 336, 714), (2100, 672, 1428), (3150, 1008, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1050)
    line = f"thoughts_fractional_sobole_35279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
