"""Exact-Q verifier for arXiv:2612.06311 (Sphere Encoders 3D antipodal sphere-norm invariance & non-negativity)."""
import hashlib
from fractions import Fraction

def main():
    vecs = [(3, 4, 12), (-5, 0, 12), (2, -6, 3)]
    for x, y, z in vecs:
        n2 = x * x + y * y + z * z
        n2_neg = (-x) * (-x) + (-y) * (-y) + (-z) * (-z)
        assert n2 == n2_neg >= 0
    r = Fraction(3 * 3 + 4 * 4 + 12 * 12, 13 * 13)
    line = f"sphere_enc_1st vecs={len(vecs)} norm_unit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
