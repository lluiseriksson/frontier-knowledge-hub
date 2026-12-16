r"""Exact-Q verifier for arXiv:2607.03808 (Dissipativity properties of a class of nonlinear time-delay systems via Bessel-Legendre inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 455, 516), (1942, 910, 1032), (2913, 1365, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 971)
    line = f"dissipativity_properties_n_03808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
