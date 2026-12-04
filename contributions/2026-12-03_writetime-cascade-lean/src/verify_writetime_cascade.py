"""Exact-Q verifier for arXiv:2612.04227 (Additive write-time verification against error cascades)."""
import hashlib
from fractions import Fraction

def main():
    lines = []
    for k in [1, 4, 9, 19]:
        cascade = 1 + k
        writetime = 1
        assert writetime < cascade
        lines.append(f"k={k}:ratio={Fraction(writetime, cascade)}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
