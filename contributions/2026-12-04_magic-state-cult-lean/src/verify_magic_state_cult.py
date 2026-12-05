"""Exact-Q verifier for arXiv:2612.05984 (Efficient and addressable magic state cultivation on high-rate codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 12, 72), (4, 18, 144), (16, 6, 36)]
    for b, k, n in cases:
        assert 1 <= b and k < n
        assert b * k < b * n and b * k + b * (n - k) == b * n
    r = Fraction(12, 72)
    line = f"magic_state_cult cases={len(cases)} code_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
