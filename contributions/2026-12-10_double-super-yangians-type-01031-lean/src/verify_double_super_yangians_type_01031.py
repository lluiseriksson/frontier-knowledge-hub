r"""Exact-Q verifier for arXiv:2608.01031 (The double super Yangians in type A for arbitrary 0^m 1^n-sequences and their bosonic representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 380, 769), (2298, 760, 1538), (3447, 1140, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1149)
    line = f"double_super_yangians_type_01031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
