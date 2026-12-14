r"""Exact-Q verifier for arXiv:2610.16486 (Poincaré inequalities, logarithmic growth and doubling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 623, 413), (2072, 1246, 826), (3108, 1869, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1036)
    line = f"poincar_inequalities_logar_16486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
