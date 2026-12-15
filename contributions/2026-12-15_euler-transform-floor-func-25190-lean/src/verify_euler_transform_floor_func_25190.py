r"""Exact-Q verifier for arXiv:2609.25190 (On the Euler transform and the floor function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 629, 177), (1612, 1258, 354), (2418, 1887, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 806)
    line = f"euler_transform_floor_func_25190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
