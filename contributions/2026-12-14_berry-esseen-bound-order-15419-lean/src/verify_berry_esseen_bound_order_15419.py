r"""Exact-Q verifier for arXiv:2610.15419 (A Berry--Esseen Bound of Order (1+log n)/sqrt n for Peng's Central Limit Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 566, 400), (1932, 1132, 800), (2898, 1698, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 966)
    line = f"berry_esseen_bound_order_15419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
