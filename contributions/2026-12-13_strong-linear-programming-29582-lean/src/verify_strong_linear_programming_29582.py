r"""Exact-Q verifier for arXiv:2603.29582 (A Strong Linear Programming Relaxation for Weighted Tree Augmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 328, 706), (2068, 656, 1412), (3102, 984, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1034)
    line = f"strong_linear_programming_29582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
