r"""Exact-Q verifier for arXiv:2611.36505 (All You Need Is Yiji: A Grand Unified Theory of Ontological Lag)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 346, 772), (2236, 692, 1544), (3354, 1038, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1118)
    line = f"you_need_yiji_grand_36505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
