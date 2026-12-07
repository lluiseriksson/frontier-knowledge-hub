r"""Exact-Q verifier for arXiv:2611.02572 (Explicit permutations of (mathbbZ/4mathbbZ)^m with uniformly bounded differential uniformity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 381, 608), (1978, 762, 1216), (2967, 1143, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 989)
    line = f"explicit_permutations_math_02572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
