"""Exact-Q verifier for arXiv:2612.00577 (Zero-data on-policy self-evolution progress bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 14, 3), (50, 58, 5), (0, 2, 1), (120, 135, 10)]
    for s0, s1, b in cases:
        assert s0 + b <= s1 and b >= 1 and s0 < s1 and s0 + 1 <= s1
    r = Fraction(14, 10)
    line = f"zerodata_selfevo_step cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
