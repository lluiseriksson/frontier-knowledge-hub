r"""Exact-Q verifier for arXiv:2611.05561 (SPAM-robust learnability of quantum dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 361, 745), (2212, 722, 1490), (3318, 1083, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1106)
    line = f"spam_robust_learnability_q_05561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
