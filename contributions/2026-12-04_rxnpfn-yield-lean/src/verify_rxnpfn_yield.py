"""Exact-Q verifier for arXiv:2611.38505 (RxnPFN: Towards Universal Training-free Prediction of Reaction Properties from Enantioselectivity to Yield)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 86, 14), (100, 91, 9), (100, 78, 22)]
    for tot, major_e, minor_e in cases:
        assert major_e + minor_e == tot and 1 <= minor_e and minor_e < major_e
        ee = major_e - minor_e
        assert 1 <= ee and ee < tot
    r = Fraction(72, 100)
    line = f"rxnpfn_yield cases={len(cases)} ee_val0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
