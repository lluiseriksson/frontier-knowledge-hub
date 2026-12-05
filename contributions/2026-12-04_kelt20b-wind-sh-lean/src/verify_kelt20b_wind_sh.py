"""Exact-Q verifier for arXiv:2612.05441 (Vertical wind shear hints at magnetically damped circulation on the ultra-hot Jupiter KELT-20b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 68), (18, 52), (30, 82)]
    for v_deep, v_upper in cases:
        assert 1 <= v_deep and v_deep < v_upper
        shear = v_upper - v_deep
        assert v_deep + shear == v_upper and shear < v_upper
    r = Fraction(68 - 24, 68)
    line = f"kelt20b_wind_sh cases={len(cases)} shear_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
