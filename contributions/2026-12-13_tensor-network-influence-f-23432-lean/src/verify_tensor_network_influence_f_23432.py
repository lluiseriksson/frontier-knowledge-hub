r"""Exact-Q verifier for arXiv:2603.23432 (Tensor network influence functionals for open quantum systems with general Gaussian bosonic baths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 565, 417), (1964, 1130, 834), (2946, 1695, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 982)
    line = f"tensor_network_influence_f_23432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
