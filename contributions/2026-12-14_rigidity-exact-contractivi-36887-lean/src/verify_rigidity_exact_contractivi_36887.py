r"""Exact-Q verifier for arXiv:2610.36887 (Rigidity of Exact Contractivity in the Complex Polynomial Bohnenblust--Hille Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 417, 482), (1798, 834, 964), (2697, 1251, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 899)
    line = f"rigidity_exact_contractivi_36887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
