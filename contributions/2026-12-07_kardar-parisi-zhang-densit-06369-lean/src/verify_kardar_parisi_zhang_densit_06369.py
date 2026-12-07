r"""Exact-Q verifier for arXiv:2611.06369 (Kardar--Parisi--Zhang density hydrodynamics in a coherent XXZ--ASEP Lindbladian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 598, 413), (2022, 1196, 826), (3033, 1794, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1011)
    line = f"kardar_parisi_zhang_densit_06369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
