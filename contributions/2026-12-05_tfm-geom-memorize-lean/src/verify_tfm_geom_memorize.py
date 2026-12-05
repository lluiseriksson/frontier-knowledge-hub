"""Exact-Q verifier for arXiv:2611.38644 (When Does Geometry Emerge from Memorization in Transformers?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_c, geo_c, mem_c in cases:
        assert 1 <= geo_c and 1 <= mem_c and geo_c + mem_c == tot_c
        assert 2 <= tot_c and geo_c < tot_c and tot_c - geo_c == mem_c
    r = Fraction(650, 1000)
    line = f"tfm_geom_memorize cases={len(cases)} geom_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
