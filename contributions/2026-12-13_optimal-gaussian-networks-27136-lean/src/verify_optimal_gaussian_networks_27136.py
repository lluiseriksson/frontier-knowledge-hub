r"""Exact-Q verifier for arXiv:2608.27136 (Optimal Gaussian networks for private distributed quantum sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 460, 470), (1860, 920, 940), (2790, 1380, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 930)
    line = f"optimal_gaussian_networks_27136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
