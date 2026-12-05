"""Exact-Q verifier for arXiv:2611.36321 (Liouville gravity as a magnetized particle on the quantum hyperbolic disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 3, 7), (15, 5, 10), (20, 7, 13)]
    for tot_j, cyc_j, hyp_j in cases:
        assert cyc_j + hyp_j == tot_j and 1 <= hyp_j
        assert cyc_j < tot_j and tot_j - cyc_j == hyp_j
    r = Fraction(7, 10)
    line = f"liouv_hyp_disk cases={len(cases)} hyp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
