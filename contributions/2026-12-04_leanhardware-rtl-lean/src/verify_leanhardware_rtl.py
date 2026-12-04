"""Exact-Q verifier for arXiv:2612.05355 (LeanHardware formal RTL bitwise full-adder carry-sum exact arithmetic identity)."""
import hashlib
from fractions import Fraction

def main():
    # Exhaustive verification of 1-bit RTL full adder: a + b + cin == 2 * cout + sum_bit
    checked = 0
    for a in (0, 1):
        for b in (0, 1):
            for cin in (0, 1):
                s = a ^ b ^ cin
                cout = (a & b) | (cin & (a ^ b))
                assert a + b + cin == 2 * cout + s
                checked += 1
    r = Fraction(checked, 8)
    line = f"leanhardware_rtl cases={checked} full_cov={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
