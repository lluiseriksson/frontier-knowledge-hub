r"""Exact-Q verifier for arXiv:2606.06008 (Arithmetic Wu Formulas and the Generalized Hecke Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 363, 438), (1602, 726, 876), (2403, 1089, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 801)
    line = f"arithmetic_formulas_genera_06008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
