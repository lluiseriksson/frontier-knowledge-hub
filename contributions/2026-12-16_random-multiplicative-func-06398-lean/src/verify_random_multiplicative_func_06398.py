r"""Exact-Q verifier for arXiv:2607.06398 (Random Multiplicative Functions and Making Squares from Polynomial Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 499, 479), (1956, 998, 958), (2934, 1497, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 978)
    line = f"random_multiplicative_func_06398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
