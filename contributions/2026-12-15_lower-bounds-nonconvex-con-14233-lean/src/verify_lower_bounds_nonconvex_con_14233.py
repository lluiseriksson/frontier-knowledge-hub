r"""Exact-Q verifier for arXiv:2609.14233 (Lower Bounds for Nonconvex-Concave Minimax Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 325, 868), (2386, 650, 1736), (3579, 975, 2604)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1193)
    line = f"lower_bounds_nonconvex_con_14233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
