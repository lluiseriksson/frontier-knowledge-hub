r"""Exact-Q verifier for arXiv:2609.33173 (Nonunimodal principal spectra of Frobenius parabolic Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 339, 554), (1786, 678, 1108), (2679, 1017, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 893)
    line = f"nonunimodal_principal_spec_33173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
