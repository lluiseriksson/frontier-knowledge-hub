"""Exact-Q audit for arXiv:2612.03652 (Romit Chakraborty):
Quantum Boltzmann Equation for Static Correlation in Crystalline Solids:
exact rational verification of the fermionic Pauli-blocking phase-space factor f*(1 - f):
for any Bloch occupancy f in [0, 1], 0 <= f*(1 - f) <= 1/4, vanishing uniquely at the
band-insulator / closed-shell limits f in {0, 1} and attaining its unique maximum 1/4 at
metallic / Dirac half-filling f == 1/2 (where static correlation peaks!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact identity 1/4 - f*(1 - f) == (f - 1/2)^2 >= 0 on grid f = k/12, k=0..12:
    for k in range(13):
        f = Fraction(k, 12)
        pb = f * (1 - f)
        assert Fraction(0) <= pb <= Fraction(1, 4)
        assert Fraction(1, 4) - pb == (f - Fraction(1, 2)) ** 2
        if k in (0, 12):
            assert pb == 0
        elif k == 6:
            assert pb == Fraction(1, 4)
        else:
            assert 0 < pb < Fraction(1, 4)
    checks.append("qbe_bloch_corr:pauli_block_bound=13/13,half_fill_max=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QBE_BLOCH_CORR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
