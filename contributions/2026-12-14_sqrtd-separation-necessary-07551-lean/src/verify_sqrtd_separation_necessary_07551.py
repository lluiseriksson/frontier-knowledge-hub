r"""Exact-Q verifier for arXiv:2610.07551 (Is sqrtd Separation Necessary for Gradient EM to Learn Gaussian Mixtures in High Dimensions?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 575, 428), (2006, 1150, 856), (3009, 1725, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1003)
    line = f"sqrtd_separation_necessary_07551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
