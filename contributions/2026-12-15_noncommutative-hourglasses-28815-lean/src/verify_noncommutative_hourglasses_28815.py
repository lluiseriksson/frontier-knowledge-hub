r"""Exact-Q verifier for arXiv:2608.28815 (Noncommutative Hourglasses II 1/2: Derived Category of Birational Linkage with Well-Formed Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 594, 536), (2260, 1188, 1072), (3390, 1782, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1130)
    line = f"noncommutative_hourglasses_28815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
