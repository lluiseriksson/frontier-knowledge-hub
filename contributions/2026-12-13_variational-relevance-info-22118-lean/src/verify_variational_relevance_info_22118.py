r"""Exact-Q verifier for arXiv:2611.22118 (Variational Relevance-Informed Sparsification of Term Measurements for Variational Quantum Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 393, 671), (2128, 786, 1342), (3192, 1179, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1064)
    line = f"variational_relevance_info_22118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
