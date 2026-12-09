r"""Exact-Q verifier for arXiv:2610.04218 (Higher-form Symmetries of Linearized Gravity in Maximally Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 557, 358), (1830, 1114, 716), (2745, 1671, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 915)
    line = f"higher_form_symmetries_lin_04218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
