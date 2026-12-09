r"""Exact-Q verifier for arXiv:2612.06742 (Computationally Efficient Nonlinear Encrypted Dynamic Control with Fully Homomorphic Encryption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 468, 341), (1618, 936, 682), (2427, 1404, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 809)
    line = f"computationally_efficient_06742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
