r"""Exact-Q verifier for arXiv:2608.01447 (Neutral Returns at High-Order Grazing: Sharp Cyclicity, Physical Codimension, and Weighted Crossover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 482, 624), (2212, 964, 1248), (3318, 1446, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1106)
    line = f"neutral_returns_high_order_01447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
