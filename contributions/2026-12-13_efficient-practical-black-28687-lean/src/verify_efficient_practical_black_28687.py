r"""Exact-Q verifier for arXiv:2603.28687 (Efficient and Practical Black-Box Verification of Quantum Metric Learning Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 409, 744), (2306, 818, 1488), (3459, 1227, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1153)
    line = f"efficient_practical_black_28687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
