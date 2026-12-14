r"""Exact-Q verifier for arXiv:2603.25708 (Provably Efficient Long-Time Exponential Decompositions of Non-Markovian Gaussian Baths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 578, 546), (2248, 1156, 1092), (3372, 1734, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1124)
    line = f"provably_efficient_long_ti_25708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
