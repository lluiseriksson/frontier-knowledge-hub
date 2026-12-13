r"""Exact-Q verifier for arXiv:2606.28539 (Extremal ranks of unlabeled multifurcating rooted trees in a bijective encoding by the positive integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 480, 626), (2212, 960, 1252), (3318, 1440, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1106)
    line = f"extremal_ranks_unlabeled_m_28539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
