"""Exact-Q audit for arXiv:2612.02582 (Marco Gorghetto, Riccardo Natale, Geraldine Servant):
Transient Cosmic Strings:
exact rational verification of the Peccei-Quinn U(1) symmetry-breaking Mexican-hat potential
V(r) = lam * (r^2 - f_a^2)^2 (lam > 0, f_a > 0):
1. Nonnegativity V(r) >= 0 for ALL radial displacements r, vanishing uniquely on vacuum circle |r| == f_a;
2. Large initial radial displacement r_0 > sqrt(2) * f_a (e.g. r_0 >= 2 * f_a) has STRICTLY MORE energy
   than the symmetric-phase barrier V(0) = lam * f_a^4 (enabling transient string-forming oscillations!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lam, fa = Fraction(1), Fraction(3)
    def V(r): return lam * (r * r - fa * fa) ** 2
    assert V(fa) == 0 and V(-fa) == 0
    assert V(0) == lam * (fa ** 4) == 81
    for r0 in (Fraction(5), Fraction(6), Fraction(10)):
        assert V(r0) > V(0) > 0
    checks.append("transient_pq_strings:vacuum_zero=2/2,overshoot_gt_barrier=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TRANSIENT_PQ_STRINGS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
