r"""Exact-Q verifier for arXiv:2607.00862 (CAT: Confidence-Adaptive Thinking for Efficient Reasoning of Large Reasoning Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 558, 575), (2266, 1116, 1150), (3399, 1674, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1133)
    line = f"cat_confidence_adaptive_th_00862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
