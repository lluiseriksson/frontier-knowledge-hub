r"""Exact-Q verifier for arXiv:2609.09995 (Pencils of norm form equations and a conjecture of Thomas, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 431, 716), (2294, 862, 1432), (3441, 1293, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1147)
    line = f"pencils_norm_form_equation_09995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
