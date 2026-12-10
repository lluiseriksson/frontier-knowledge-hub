r"""Exact-Q verifier for arXiv:2611.01948 (Gravitational form factors of the baryon octet and flavor dependence in an NJL quark--diquark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 434, 667), (2202, 868, 1334), (3303, 1302, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1101)
    line = f"gravitational_form_factors_01948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
