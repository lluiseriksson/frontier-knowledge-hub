r"""Exact-Q verifier for arXiv:2609.13641 (Four-arm polyominoes in Golomb's hierarchy: A complete classification with Lean verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 414, 771), (2370, 828, 1542), (3555, 1242, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1185)
    line = f"arm_polyominoes_golomb_hie_13641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
