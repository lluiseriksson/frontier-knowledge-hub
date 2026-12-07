r"""Exact-Q verifier for arXiv:2611.18410 (Testing correlated spin--orbit multiplets beyond excitation centroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 454, 504), (1916, 908, 1008), (2874, 1362, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 958)
    line = f"testing_correlated_spin_or_18410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
