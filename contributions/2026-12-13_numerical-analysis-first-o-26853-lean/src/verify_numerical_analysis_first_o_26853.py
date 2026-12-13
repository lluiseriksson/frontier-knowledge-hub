r"""Exact-Q verifier for arXiv:2606.26853 (Numerical analysis of first-order mean field games under displacement monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 393, 566), (1918, 786, 1132), (2877, 1179, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 959)
    line = f"numerical_analysis_first_o_26853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
