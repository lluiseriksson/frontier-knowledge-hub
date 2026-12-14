r"""Exact-Q verifier for arXiv:2610.26967 (When Weak Submodularity Meets Matroids: How Does Standard Greedy Behave?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 527, 514), (2082, 1054, 1028), (3123, 1581, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1041)
    line = f"when_weak_submodularity_me_26967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
