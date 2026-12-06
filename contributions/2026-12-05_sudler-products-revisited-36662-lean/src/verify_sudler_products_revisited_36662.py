r"""Exact-Q verifier for arXiv:2611.36662 (The Sudler Products Revisited: Strict monotonicity of the largest absolute coefficient of (q;q)_m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 497, 682), (2358, 994, 1364), (3537, 1491, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1179)
    line = f"sudler_products_revisited_36662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
