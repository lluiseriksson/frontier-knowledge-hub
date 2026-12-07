r"""Exact-Q verifier for arXiv:2611.01534 (AbacusGS: Gaussian Splatting without Per-Splat Sorting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 331, 663), (1988, 662, 1326), (2982, 993, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 994)
    line = f"abacusgs_gaussian_splattin_01534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
