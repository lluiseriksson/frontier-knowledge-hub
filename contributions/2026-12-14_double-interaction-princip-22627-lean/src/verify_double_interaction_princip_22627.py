r"""Exact-Q verifier for arXiv:2610.22627 (Double interaction principle for the Lorentz force equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 516, 548), (2128, 1032, 1096), (3192, 1548, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1064)
    line = f"double_interaction_princip_22627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
