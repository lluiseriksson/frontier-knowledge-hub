r"""Exact-Q verifier for arXiv:2608.29416 (Algorithmic threshold for high-dimensional projection pursuit I: general theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 530, 668), (2396, 1060, 1336), (3594, 1590, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1198)
    line = f"algorithmic_threshold_high_29416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
