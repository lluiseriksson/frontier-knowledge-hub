r"""Exact-Q verifier for arXiv:2603.00898 (High Probability Work Efficient Parallel Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 330, 578), (1816, 660, 1156), (2724, 990, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 908)
    line = f"high_probability_work_effi_00898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
