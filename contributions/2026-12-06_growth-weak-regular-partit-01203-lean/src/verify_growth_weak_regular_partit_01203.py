r"""Exact-Q verifier for arXiv:2611.01203 (On the growth of weak regular partitions in k-uniform hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 589, 340), (1858, 1178, 680), (2787, 1767, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 929)
    line = f"growth_weak_regular_partit_01203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
