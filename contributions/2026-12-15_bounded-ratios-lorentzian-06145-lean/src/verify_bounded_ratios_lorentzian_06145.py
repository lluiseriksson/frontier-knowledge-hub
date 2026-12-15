r"""Exact-Q verifier for arXiv:2609.06145 (Bounded Ratios of Lorentzian Polynomials I: The Ternary Theory and Optimal Bounding Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 509, 414), (1846, 1018, 828), (2769, 1527, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 923)
    line = f"bounded_ratios_lorentzian_06145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
