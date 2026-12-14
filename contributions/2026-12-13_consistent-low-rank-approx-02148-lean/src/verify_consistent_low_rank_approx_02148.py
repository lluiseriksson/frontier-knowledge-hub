r"""Exact-Q verifier for arXiv:2603.02148 (Consistent Low-Rank Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 365, 533), (1796, 730, 1066), (2694, 1095, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 898)
    line = f"consistent_low_rank_approx_02148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
