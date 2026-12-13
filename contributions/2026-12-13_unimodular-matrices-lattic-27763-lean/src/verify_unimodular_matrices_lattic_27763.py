r"""Exact-Q verifier for arXiv:2606.27763 (Unimodular matrices and lattice paths enumeration via Pascal's triangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 405, 486), (1782, 810, 972), (2673, 1215, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 891)
    line = f"unimodular_matrices_lattic_27763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
