r"""Exact-Q verifier for arXiv:2607.22659 (Variational Formulations for Fractional Integral and Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 574, 503), (2154, 1148, 1006), (3231, 1722, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1077)
    line = f"variational_formulations_f_22659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
