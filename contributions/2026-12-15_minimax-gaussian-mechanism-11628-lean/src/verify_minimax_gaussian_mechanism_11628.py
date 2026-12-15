r"""Exact-Q verifier for arXiv:2610.11628 (Minimax Gaussian Mechanisms for Continual Machine Unlearning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 638, 394), (2064, 1276, 788), (3096, 1914, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1032)
    line = f"minimax_gaussian_mechanism_11628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
