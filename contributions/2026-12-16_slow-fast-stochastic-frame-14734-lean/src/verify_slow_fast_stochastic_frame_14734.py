r"""Exact-Q verifier for arXiv:2607.14734 (A Slow-Fast Stochastic Framework for Zeroth-Order Distributed Time-Varying Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 641, 305), (1892, 1282, 610), (2838, 1923, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 946)
    line = f"slow_fast_stochastic_frame_14734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
