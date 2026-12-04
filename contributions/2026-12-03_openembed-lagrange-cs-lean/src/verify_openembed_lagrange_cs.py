"""Exact-Q verifier for arXiv:2612.02432 (OpenEmbed 3D Lagrange Cauchy-Schwarz cosine bound)."""
import hashlib
from fractions import Fraction

def main():
    u = (Fraction(3, 1), Fraction(-2, 1), Fraction(6, 1))
    v = (Fraction(1, 1), Fraction(4, 1), Fraction(-2, 1))
    dot = sum(a * b for a, b in zip(u, v))
    nu2 = sum(a * a for a in u)
    nv2 = sum(b * b for b in v)
    cx = (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])
    nc2 = sum(c * c for c in cx)
    assert nu2 * nv2 - dot * dot == nc2
    assert dot * dot <= nu2 * nv2
    line = f"dot={dot} nu2={nu2} nv2={nv2} cross2={nc2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
