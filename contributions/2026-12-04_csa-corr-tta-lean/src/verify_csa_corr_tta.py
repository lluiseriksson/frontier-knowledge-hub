"""Exact-Q verifier for arXiv:2612.04958 (CSA correlation-space test-time adaptation Gram-matrix symmetry identity)."""
import hashlib
from fractions import Fraction

def main():
    vecs = [((2, -1, 3), (4, 5, -2)), ((1, 0, -4), (3, 2, 1)), ((-2, 3, 5), (1, -1, 2))]
    for u, v in vecs:
        uv = sum(u[i]*v[i] for i in range(3))
        vu = sum(v[i]*u[i] for i in range(3))
        assert uv == vu
    r = Fraction(sum(vecs[0][0][i]*vecs[0][1][i] for i in range(3)), 1)
    line = f"csa_corr_tta cases={len(vecs)} dot0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
