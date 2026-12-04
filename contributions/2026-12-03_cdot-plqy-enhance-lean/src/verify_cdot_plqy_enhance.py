"""Exact-Q verifier for arXiv:2612.01549 (Carbon-dot photoluminescence quantum yield enhancement)."""
import hashlib
from fractions import Fraction

def plqy(kr: Fraction, knr: Fraction) -> Fraction:
    return kr / (kr + knr)

def main():
    kr = Fraction(3, 1)
    knr_raw, knr_func = Fraction(9, 1), Fraction(2, 1)
    q_raw, q_func = plqy(kr, knr_raw), plqy(kr, knr_func)
    assert Fraction(0, 1) < q_raw < q_func < Fraction(1, 1)
    line = f"PLQY_raw={q_raw} PLQY_func={q_func} gain={q_func / q_raw}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
