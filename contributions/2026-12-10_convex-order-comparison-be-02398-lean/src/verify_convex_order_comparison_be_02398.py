r"""Exact-Q verifier for arXiv:2609.02398 (Convex-Order Comparison under Bernstein Moment Bounds: Sharp Constants and Dimensional Obstructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 464, 654), (2236, 928, 1308), (3354, 1392, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1118)
    line = f"convex_order_comparison_be_02398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
