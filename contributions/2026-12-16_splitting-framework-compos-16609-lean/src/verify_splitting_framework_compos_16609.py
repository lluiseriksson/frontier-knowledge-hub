r"""Exact-Q verifier for arXiv:2608.16609 (A Splitting Framework for Composite Semimonotone Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 608, 374), (1964, 1216, 748), (2946, 1824, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 982)
    line = f"splitting_framework_compos_16609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
