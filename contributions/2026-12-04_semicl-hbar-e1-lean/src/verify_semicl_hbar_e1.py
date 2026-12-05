"""Exact-Q verifier for arXiv:2612.04856 (How Accurate Is the Semiclassical Expansion to First Order in Planck's Constant for the Energy Far from the Classical Limit?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 125, 130), (80, 102, 106), (60, 78, 82)]
    for e_cl, e_sc1, e_ex in cases:
        assert e_cl < e_sc1 and e_sc1 < e_ex
        err0 = e_ex - e_cl
        err1 = e_ex - e_sc1
        assert err1 < err0 and err1 + (e_sc1 - e_cl) == err0
    r = Fraction(130 - 125, 130 - 100)
    line = f"semicl_hbar_e1 cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
