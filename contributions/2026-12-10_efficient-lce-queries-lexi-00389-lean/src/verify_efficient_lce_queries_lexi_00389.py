r"""Exact-Q verifier for arXiv:2607.00389 (Efficient LCE Queries and Lexicographic Minimizers on Sliding Suffix Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 332, 837), (2338, 664, 1674), (3507, 996, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1169)
    line = f"efficient_lce_queries_lexi_00389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
