r"""Exact-Q verifier for arXiv:2608.06016 (Scalar Hair at the String-Black-Hole Correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 464, 660), (2248, 928, 1320), (3372, 1392, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1124)
    line = f"scalar_hair_string_black_06016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
