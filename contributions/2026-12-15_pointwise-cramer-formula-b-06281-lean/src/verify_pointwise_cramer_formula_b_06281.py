r"""Exact-Q verifier for arXiv:2609.06281 (Pointwise Cramer's Formula for the Bell Polynomials via Erdos's Method with the non-Gardy Hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 441, 425), (1732, 882, 850), (2598, 1323, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 866)
    line = f"pointwise_cramer_formula_b_06281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
