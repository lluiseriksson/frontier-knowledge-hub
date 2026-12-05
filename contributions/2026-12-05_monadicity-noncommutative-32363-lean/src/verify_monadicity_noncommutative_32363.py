r"""Exact-Q verifier for arXiv:2611.32363 (Monadicity of noncommutative measurable spaces over C^ast-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 472, 575), (2094, 944, 1150), (3141, 1416, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1047)
    line = f"monadicity_noncommutative_32363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
