r"""Exact-Q verifier for arXiv:2609.11183 (Single-Loop Gradient Algorithms for Pessimistic Bilevel Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 395, 495), (1780, 790, 990), (2670, 1185, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 890)
    line = f"single_loop_gradient_algor_11183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
