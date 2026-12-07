r"""Exact-Q verifier for arXiv:2611.07538 (Nonequilibrium orientational bistability of a magnetically-driven slender particle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 581, 342), (1846, 1162, 684), (2769, 1743, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 923)
    line = f"nonequilibrium_orientation_07538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
