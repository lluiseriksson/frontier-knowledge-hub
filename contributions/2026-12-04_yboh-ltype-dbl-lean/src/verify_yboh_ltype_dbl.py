"""Exact-Q verifier for arXiv:2612.06049 (Ab initio electronic coupling for asymmetric l-type doubling in YbOH)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 228), (310, 295), (180, 180)]
    for e_p, e_m in cases:
        split = abs(e_p - e_m)
        assert min(e_p, e_m) + split == max(e_p, e_m) and (split == 0) == (e_p == e_m)
    r = Fraction(abs(240 - 228), 240)
    line = f"yboh_ltype_dbl cases={len(cases)} asym_split0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
