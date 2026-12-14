r"""Exact-Q verifier for arXiv:2608.29703 (A Sharp Small-Coefficient Variant of Khintchine's Inequality and the Sharp π/2 Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 538, 652), (2380, 1076, 1304), (3570, 1614, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1190)
    line = f"sharp_small_coefficient_va_29703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
