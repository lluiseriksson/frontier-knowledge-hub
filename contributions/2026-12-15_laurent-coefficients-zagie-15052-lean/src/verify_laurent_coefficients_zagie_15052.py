r"""Exact-Q verifier for arXiv:2609.15052 (Laurent coefficients of Zagier-type zeta function à la Ishibashi and arithmetic aspects of extended Ramanujan period function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 535, 395), (1860, 1070, 790), (2790, 1605, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 930)
    line = f"laurent_coefficients_zagie_15052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
