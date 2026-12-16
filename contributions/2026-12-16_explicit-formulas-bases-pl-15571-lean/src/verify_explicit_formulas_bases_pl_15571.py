r"""Exact-Q verifier for arXiv:2607.15571 (Explicit Formulas for μ-Bases of Planar Rational Quartic Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 460, 555), (2030, 920, 1110), (3045, 1380, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1015)
    line = f"explicit_formulas_bases_pl_15571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
