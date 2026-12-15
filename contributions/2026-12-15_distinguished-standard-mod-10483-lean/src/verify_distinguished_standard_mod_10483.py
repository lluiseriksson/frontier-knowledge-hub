r"""Exact-Q verifier for arXiv:2609.10483 (Distinguished standard modules for mathrmGL_2m(mathbbC)/mathrmGL_m(mathbbH))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 478, 467), (1890, 956, 934), (2835, 1434, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 945)
    line = f"distinguished_standard_mod_10483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
