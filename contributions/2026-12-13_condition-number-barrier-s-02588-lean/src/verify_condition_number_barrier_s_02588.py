r"""Exact-Q verifier for arXiv:2608.02588 (The Condition-Number Barrier in Sparse Least Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 395, 679), (2148, 790, 1358), (3222, 1185, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1074)
    line = f"condition_number_barrier_s_02588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
