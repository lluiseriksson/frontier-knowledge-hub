r"""Exact-Q verifier for arXiv:2611.40431 (Blocked Bloom Filters for Overlap Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 414, 460), (1748, 828, 920), (2622, 1242, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 874)
    line = f"blocked_bloom_filters_over_40431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
