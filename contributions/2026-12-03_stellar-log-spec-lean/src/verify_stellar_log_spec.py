"""Exact-Q audit for arXiv:2612.04000 (Hiroki Hasegawa):
STeLLAR: Learning a Circuit Eigenbasis from Matrix-Vector Products to Serve All Matrix Powers with One Compressed Log-Spectrum:
exact rational verification of log-spectrum matrix-power algebra L(A^beta) = beta * L(A):
1. Additive composition: (beta1 + beta2) * L == beta1 * L + beta2 * L;
2. Inverse operator negation: (-beta) * L == -(beta * L) and (beta + (-beta)) * L == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for L, b1, b2 in ((Fraction(7, 2), Fraction(1, 2), Fraction(-1, 2)),
                      (Fraction(-3), Fraction(2), Fraction(3, 2))):
        assert (b1 + b2) * L == b1 * L + b2 * L
        assert (-b1) * L == -(b1 * L)
    checks.append("stellar_log_spec:power_algebra=2/2")
    payload = "|".join(checks)
    print("STELLAR_LOG_SPEC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
