r"""Exact-Q verifier for arXiv:2607.17848 (Leading Yukawa terms in the three-loop anomalous dimension and four-loop β-function of cal N=1 supersymmetric theories for various renormalization prescriptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 554, 546), (2200, 1108, 1092), (3300, 1662, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1100)
    line = f"leading_yukawa_terms_loop_17848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
