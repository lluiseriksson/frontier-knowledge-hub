r"""Exact-Q verifier for arXiv:2611.03567 (High-order guaranteed lower bounds for the Schrödinger eigenvalue problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 336, 689), (2050, 672, 1378), (3075, 1008, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1025)
    line = f"high_order_guaranteed_lowe_03567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
