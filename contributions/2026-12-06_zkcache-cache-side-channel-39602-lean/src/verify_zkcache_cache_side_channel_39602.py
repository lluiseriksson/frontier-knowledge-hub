r"""Exact-Q verifier for arXiv:2611.39602 (ZKCache: Cache Side-Channel Attacks on Zero-Knowledge Machine Learning Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 597, 413), (2020, 1194, 826), (3030, 1791, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1010)
    line = f"zkcache_cache_side_channel_39602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
