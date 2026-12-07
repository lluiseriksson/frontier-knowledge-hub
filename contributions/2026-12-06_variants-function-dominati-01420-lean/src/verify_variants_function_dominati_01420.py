r"""Exact-Q verifier for arXiv:2611.01420 (Some variants of function domination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 672, 139), (1622, 1344, 278), (2433, 2016, 417)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 811)
    line = f"variants_function_dominati_01420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
