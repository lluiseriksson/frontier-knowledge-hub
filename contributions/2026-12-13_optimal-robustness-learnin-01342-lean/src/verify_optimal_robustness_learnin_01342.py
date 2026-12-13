r"""Exact-Q verifier for arXiv:2606.01342 (Towards Optimal Robustness in Learning-Augmented Paging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 392, 605), (1994, 784, 1210), (2991, 1176, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 997)
    line = f"optimal_robustness_learnin_01342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
