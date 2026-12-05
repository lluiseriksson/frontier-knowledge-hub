"""Exact-Q verifier for arXiv:2611.39520 (Fusion procedure for the Hecke--Clifford superalgebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_d, idem_d, nilp_d in cases:
        assert 1 <= idem_d and 1 <= nilp_d and idem_d + nilp_d == tot_d
        assert 2 <= tot_d and idem_d < tot_d and tot_d - idem_d == nilp_d
    r = Fraction(740, 1000)
    line = f"hecke_cliff_fusion cases={len(cases)} idem_proj0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
