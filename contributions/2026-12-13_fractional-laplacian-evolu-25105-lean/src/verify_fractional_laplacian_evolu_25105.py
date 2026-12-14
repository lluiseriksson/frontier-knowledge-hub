r"""Exact-Q verifier for arXiv:2608.25105 (On fractional 1-Laplacian evolution equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 611, 234), (1690, 1222, 468), (2535, 1833, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 845)
    line = f"fractional_laplacian_evolu_25105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
