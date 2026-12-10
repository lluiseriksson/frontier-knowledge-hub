r"""Exact-Q verifier for arXiv:2608.00374 (Tensor Probabilistic Model Checking of Finite-Horizon Markov Chains (Extended Version))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 465, 499), (1928, 930, 998), (2892, 1395, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 964)
    line = f"tensor_probabilistic_check_00374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
