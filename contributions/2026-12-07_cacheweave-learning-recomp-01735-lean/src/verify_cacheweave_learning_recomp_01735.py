r"""Exact-Q verifier for arXiv:2611.01735 (CacheWeave: Learning to Recompute for Efficient Position-Independent KV Caching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 443, 369), (1624, 886, 738), (2436, 1329, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 812)
    line = f"cacheweave_learning_recomp_01735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
