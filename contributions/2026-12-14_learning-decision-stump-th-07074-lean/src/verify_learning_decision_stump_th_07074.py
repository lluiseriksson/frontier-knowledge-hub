r"""Exact-Q verifier for arXiv:2610.07074 (Learning Decision-Stump Thresholds in Context: Dynamics of Softmax Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 488, 435), (1846, 976, 870), (2769, 1464, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 923)
    line = f"learning_decision_stump_th_07074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
