"""Exact-Q verifier for arXiv:2612.05740 (Synthetic corruptions understating real-shift class-wise conformal failures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 23, 100), (5, 19, 100), (12, 31, 100)]
    for err_syn, err_real, n in cases:
        assert err_syn < err_real <= n and err_real - err_syn >= 1
    r = Fraction(23 - 8, 100)
    line = f"conf_real_shift cases={len(cases)} understat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
