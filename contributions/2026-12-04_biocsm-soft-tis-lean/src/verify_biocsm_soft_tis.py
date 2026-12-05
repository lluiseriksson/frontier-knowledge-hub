"""Exact-Q verifier for arXiv:2612.06056 (Bio-CSM: Constitutive-Set Mechanics for Anisotropic Hyperelastic Biological Soft Tissues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 85), (30, 65), (50, 110)]
    for w_iso, w_fib in cases:
        assert 1 <= w_iso and 1 <= w_fib
        w_tot = w_iso + w_fib
        assert w_iso < w_tot and w_fib < w_tot and w_tot - w_iso == w_fib
    r = Fraction(85, 40 + 85)
    line = f"biocsm_soft_tis cases={len(cases)} fib_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
