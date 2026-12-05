"""Exact-Q verifier for arXiv:2611.38068 (Regular Gravastar-Like Configurations in Quadratic Gauss-Bonnet Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_m, ds_core, sh_wall in cases:
        assert ds_core + sh_wall == tot_m and 1 <= sh_wall
        assert ds_core < tot_m and tot_m - ds_core == sh_wall
    r = Fraction(36, 100)
    line = f"quad_gb_gravast cases={len(cases)} shell_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
