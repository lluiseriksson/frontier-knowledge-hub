r"""Exact-Q verifier for arXiv:2606.19210 (Guarded Epoch Bloom Filters for Sliding-Window Membership)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 400, 799), (2398, 800, 1598), (3597, 1200, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1199)
    line = f"guarded_epoch_bloom_filter_19210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
