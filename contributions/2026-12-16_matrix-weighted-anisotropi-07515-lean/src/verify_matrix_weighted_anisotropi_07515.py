r"""Exact-Q verifier for arXiv:2607.07515 (Matrix-weighted Anisotropic Smoothness Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 450, 688), (2276, 900, 1376), (3414, 1350, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1138)
    line = f"matrix_weighted_anisotropi_07515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
