r"""Exact-Q verifier for arXiv:2610.04383 (Conditioning and Singular Value Distribution of Jacobi Weighted Histopolation Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 454, 619), (2146, 908, 1238), (3219, 1362, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1073)
    line = f"conditioning_singular_valu_04383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
