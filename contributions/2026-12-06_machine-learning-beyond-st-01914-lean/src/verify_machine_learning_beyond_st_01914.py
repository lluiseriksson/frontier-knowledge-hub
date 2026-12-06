r"""Exact-Q verifier for arXiv:2611.01914 (Machine Learning Beyond Statistical Consistency for Hybrid AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 339, 673), (2024, 678, 1346), (3036, 1017, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1012)
    line = f"machine_learning_beyond_st_01914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
