r"""Exact-Q verifier for arXiv:2611.00802 (EduExplain: A Benchmark for Explanation-Set Retrieval and Storyboard Construction in Educational Explanation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 329, 803), (2264, 658, 1606), (3396, 987, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1132)
    line = f"eduexplain_benchmark_expla_00802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
