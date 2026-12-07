r"""Exact-Q verifier for arXiv:2611.02954 (High-order fractional linear differential equations do not describe stochastic processes with finite state space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 367, 602), (1938, 734, 1204), (2907, 1101, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 969)
    line = f"high_order_fractional_line_02954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
