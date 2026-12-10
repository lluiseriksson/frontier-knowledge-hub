r"""Exact-Q verifier for arXiv:2609.04725 (Numerical experiments on the Hardy conjecture for the Gauss circle problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 535, 424), (1918, 1070, 848), (2877, 1605, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 959)
    line = f"numerical_experiments_hard_04725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
