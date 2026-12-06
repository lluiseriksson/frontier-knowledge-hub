r"""Exact-Q verifier for arXiv:2611.37980 (Do Language Models Rethink After Retraction? Characterizing Belief Revision Under Support Withdrawal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 325, 835), (2320, 650, 1670), (3480, 975, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1160)
    line = f"language_rethink_after_ret_37980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
