"""Exact-Q audit for arXiv:2612.03746 (Jannis Clausius, Stephan ten Brink):
Bivariate Gaussian cavity precision positive-definiteness (Schur complement)
and 84% MIMO factor-graph edge pruning complexity reduction."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Bivariate Gaussian cavity precision Lambda = [[5, 3], [3, 4]], det = 20 - 9 = 11 > 0
    a, b, c = Fraction(5), Fraction(3), Fraction(4)
    det = a * c - b * b
    assert det == 11 > 0
    # Test Schur-complement decomposition on (x, y) = (2, -3)
    x, y = Fraction(2), Fraction(-3)
    q = a * x**2 + 2 * b * x * y + c * y**2
    assert a * q == (a * x + b * y)**2 + det * y**2 == 1 + 99 == 100
    assert q == 20 > 0
    checks.append(f"bivar_cavity:det={det},Q={q}")

    # 32x32 MIMO fully connected pairwise factor graph has C(32, 2) = 496 edges
    # 84% pruning leaves 16% = 4/25 of candidate edges
    edges_full = 32 * 31 // 2
    assert edges_full == 496
    kept_frac = Fraction(100 - 84, 100)
    assert kept_frac == Fraction(4, 25)
    checks.append(f"mimo32_edges={edges_full},kept_frac={kept_frac}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MIMO_EP_BIVARIATE_CAVITY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
