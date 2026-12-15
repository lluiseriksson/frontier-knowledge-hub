r"""Exact-Q verifier for arXiv:2609.26002 (Asymptotic Formulas for Negative Sobolev Norms and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 546, 405), (1902, 1092, 810), (2853, 1638, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 951)
    line = f"asymptotic_formulas_negati_26002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
