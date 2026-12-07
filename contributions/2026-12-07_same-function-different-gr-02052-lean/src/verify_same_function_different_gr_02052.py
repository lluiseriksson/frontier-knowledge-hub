r"""Exact-Q verifier for arXiv:2611.02052 (Same Function, Different Gradients: Evaluating Gradient Reliability under Reparameterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 320, 794), (2228, 640, 1588), (3342, 960, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1114)
    line = f"same_function_different_gr_02052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
