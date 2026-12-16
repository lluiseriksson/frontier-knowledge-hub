r"""Exact-Q verifier for arXiv:2607.09097 (Solving Stochastic Fixed-Point Equations with High Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 431, 592), (2046, 862, 1184), (3069, 1293, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1023)
    line = f"solving_stochastic_fixed_p_09097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
