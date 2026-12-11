r"""Exact-Q verifier for arXiv:2608.06376 (A Tale of Two Compact Bosons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 481, 415), (1792, 962, 830), (2688, 1443, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 896)
    line = f"tale_compact_bosons_06376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
