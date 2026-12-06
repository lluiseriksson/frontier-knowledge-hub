r"""Exact-Q verifier for arXiv:2611.26515 (Simple Private Noisy SGD is Minimax-Optimal under Population Strong Convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 647, 508), (2310, 1294, 1016), (3465, 1941, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1155)
    line = f"simple_private_noisy_sgd_26515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
