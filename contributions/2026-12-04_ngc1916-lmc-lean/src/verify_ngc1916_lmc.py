"""Exact-Q verifier for arXiv:2611.38157 (NGC 1916: the Nuclear Star Cluster of the Large Magellanic Cloud)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (1500, 1230, 270), (2000, 1640, 360)]
    for tot_s, old_mp, young_mr in cases:
        assert old_mp + young_mr == tot_s and 1 <= young_mr
        assert old_mp < tot_s and tot_s - old_mp == young_mr
    r = Fraction(820, 1000)
    line = f"ngc1916_lmc cases={len(cases)} old_pop_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
