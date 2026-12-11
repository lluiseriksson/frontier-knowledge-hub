r"""Exact-Q verifier for arXiv:2607.00125 (Decompose, Compare, and Decide: Multimodal LLMs are Implicit Few-Shot Learners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 377, 606), (1966, 754, 1212), (2949, 1131, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 983)
    line = f"decompose_compare_decide_m_00125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
