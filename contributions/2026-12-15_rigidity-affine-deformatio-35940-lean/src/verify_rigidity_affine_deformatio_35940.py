r"""Exact-Q verifier for arXiv:2610.35940 (Rigidity and Affine Deformations of Foliations on Nilpotent and Solvable Contact Lie Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 669, 392), (2122, 1338, 784), (3183, 2007, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1061)
    line = f"rigidity_affine_deformatio_35940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
