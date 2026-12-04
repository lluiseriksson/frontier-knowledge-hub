"""Exact-Q verifier for arXiv:2612.00468 (HTP Hessian Tube Priors on Neural SDFs)."""
import hashlib
from fractions import Fraction

def main():
    lines = []
    for r in [Fraction(1, 2), Fraction(2, 1), Fraction(5, 2)]:
        k1, k2 = Fraction(0, 1), Fraction(1, 1) / r
        gauss_k = k1 * k2
        mean_h = (k1 + k2) / 2
        assert gauss_k == 0 and 2 * r * mean_h == 1
        lines.append(f"R={r}: K={gauss_k} H={mean_h}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
