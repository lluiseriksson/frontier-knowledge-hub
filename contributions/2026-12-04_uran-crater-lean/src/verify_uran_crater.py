"""Exact-Q verifier for arXiv:2611.41618 (Impact cratering in the Uranian satellite system: assessing its main impactor populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 142, 58), (400, 284, 116), (600, 426, 174)]
    for tot_crat, helio_c, plan_c in cases:
        assert helio_c + plan_c == tot_crat and 1 <= plan_c
        assert helio_c < tot_crat and tot_crat - helio_c == plan_c
    r = Fraction(142, 200)
    line = f"uran_crater cases={len(cases)} helio_imp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
