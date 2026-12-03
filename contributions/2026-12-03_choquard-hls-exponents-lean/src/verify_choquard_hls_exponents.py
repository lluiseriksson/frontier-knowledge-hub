"""Exact-Q audit for arXiv:2612.03864 (Jiexiong Jin, Jianlun Liu, Hong-Rui Sun):
Choquard equation with nonlocal perturbation: Hardy-Littlewood-Sobolev critical
exponents 2_alpha = (N+alpha)/N and 2_alpha* = (N+alpha)/(N-2) for N >= 3, 0 < alpha < N."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Check across dimensions N = 3, 4, 5 and Riesz orders alpha in (0, N)
    samples = [(3, 1), (3, 2), (4, 2), (5, 3)]
    out = []
    for N, alpha in samples:
        e_lo = Fraction(N + alpha, N)
        e_hi = Fraction(N + alpha, N - 2)
        assert 1 < e_lo < 2
        assert e_lo < e_hi
        width = e_hi - e_lo
        assert width == Fraction(2 * (N + alpha), N * (N - 2)) > 0
        out.append(f"({N},{alpha}):[{e_lo},{e_hi}]")
    checks.append(";".join(out))

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CHOQUARD_HLS_EXPONENTS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
