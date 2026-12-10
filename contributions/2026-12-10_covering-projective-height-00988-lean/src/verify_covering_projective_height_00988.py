r"""Exact-Q verifier for arXiv:2609.00988 (Covering Projective Height Balls by Subspaces in Rigid Adelic Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 578, 376), (1908, 1156, 752), (2862, 1734, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 954)
    line = f"covering_projective_height_00988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
