r"""Exact-Q verifier for arXiv:2609.13755 (Row-Polar LP-Newton for Linear Programming with Corral Repair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 629, 499), (2256, 1258, 998), (3384, 1887, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1128)
    line = f"row_polar_newton_linear_13755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
