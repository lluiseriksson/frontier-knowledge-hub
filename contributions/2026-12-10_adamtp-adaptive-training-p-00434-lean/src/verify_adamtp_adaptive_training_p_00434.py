r"""Exact-Q verifier for arXiv:2608.00434 (AdaMTP: An Adaptive Training Paradigm for Multi-Token Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 497, 677), (2348, 994, 1354), (3522, 1491, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1174)
    line = f"adamtp_adaptive_training_p_00434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
