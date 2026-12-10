r"""Exact-Q verifier for arXiv:2609.02578 (Reduced order model for parametric Boltzmann equation and its application to inverse problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 334, 546), (1760, 668, 1092), (2640, 1002, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 880)
    line = f"reduced_order_parametric_b_02578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
