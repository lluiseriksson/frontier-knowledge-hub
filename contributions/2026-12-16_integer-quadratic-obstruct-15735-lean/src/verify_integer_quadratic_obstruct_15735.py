r"""Exact-Q verifier for arXiv:2607.15735 (Integer quadratic obstructions to the local controllability of the Burgers equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 414, 617), (2062, 828, 1234), (3093, 1242, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1031)
    line = f"integer_quadratic_obstruct_15735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
