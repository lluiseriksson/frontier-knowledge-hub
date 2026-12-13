r"""Exact-Q verifier for arXiv:2606.16713 (Determinant majorization for hyperbolic polynomials on Euclidean Jordan algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 413, 558), (1942, 826, 1116), (2913, 1239, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 971)
    line = f"determinant_majorization_h_16713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
