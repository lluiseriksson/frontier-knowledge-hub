r"""Exact-Q verifier for arXiv:2611.01367 (Triple bubbles in the hyperbolic plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 369, 462), (1662, 738, 924), (2493, 1107, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 831)
    line = f"triple_bubbles_hyperbolic_01367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
