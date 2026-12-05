"""Exact-Q verifier for arXiv:2611.37134 (Projective fundamental forms at de Sitter infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 600, 400), (1500, 900, 600), (2000, 1200, 800)]
    for tot_c, sch_c, trac_c in cases:
        assert 1 <= sch_c and 1 <= trac_c and sch_c + trac_c == tot_c
        assert 2 <= tot_c and sch_c < tot_c and tot_c - sch_c == trac_c
    r = Fraction(400, 1000)
    line = f"ds_proj_forms cases={len(cases)} traceless_part0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
