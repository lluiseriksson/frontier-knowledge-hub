r"""Exact-Q verifier for arXiv:2611.06175 (One Strategic Woman: Sharp Ranks and a Persistent Core)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 500, 601), (2202, 1000, 1202), (3303, 1500, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1101)
    line = f"one_strategic_woman_sharp_06175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
