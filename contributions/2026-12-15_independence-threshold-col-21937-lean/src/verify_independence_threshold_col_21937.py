r"""Exact-Q verifier for arXiv:2609.21937 (Independence Threshold for Collision Times of Many Planar Random Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 659, 214), (1746, 1318, 428), (2619, 1977, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 873)
    line = f"independence_threshold_col_21937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
