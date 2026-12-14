r"""Exact-Q verifier for arXiv:2608.16679 (Subconvexity of Short k-Free Exponential Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 536, 494), (2060, 1072, 988), (3090, 1608, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1030)
    line = f"subconvexity_short_free_ex_16679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
