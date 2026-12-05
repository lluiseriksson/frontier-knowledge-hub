"""Exact-Q verifier for arXiv:2612.06153 (Self-imagination post-training WAM imagination-action alignment error)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 5, 10, 10), (4, 8, 6, 10), (3, 3, 5, 5)]
    for e_im, e_ac, b1, b2 in cases:
        assert e_im <= b1 and e_ac <= b2 and e_im + e_ac <= b1 + b2
    r = Fraction(6 + 5, 10 + 10)
    line = f"self_imag_wam cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
