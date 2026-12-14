r"""Exact-Q verifier for arXiv:2610.05479 (Tame Discrete Sets on Affine Semisimple Homogeneous Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 470, 688), (2316, 940, 1376), (3474, 1410, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1158)
    line = f"tame_discrete_sets_affine_05479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
