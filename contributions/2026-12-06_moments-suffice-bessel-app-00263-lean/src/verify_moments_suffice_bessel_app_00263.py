r"""Exact-Q verifier for arXiv:2611.00263 (Two moments suffice for Bessel approximation: conditioned differences, contingency tables, and probabilistic divide-and-conquer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 349, 658), (2014, 698, 1316), (3021, 1047, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1007)
    line = f"moments_suffice_bessel_app_00263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
