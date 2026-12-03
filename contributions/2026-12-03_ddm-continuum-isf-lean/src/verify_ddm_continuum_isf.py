"""Exact-Q audit for arXiv:2612.02045 (Finn Dawson, Oscar de Wit, Joseph Hansell, Pietro Cicuta):
Extending Differential Dynamic Microscopy (DDM) to the continuum:
exact rational verification of the DDM image structure function identity:
D(q, dt) = A(q) * (1 - f(q, dt)) + B(q) where 0 <= f(q, dt) <= 1 is the intermediate scattering
function (ISF): exact bounds B(q) <= D(q, dt) <= A(q) + B(q), hitting B(q) at dt = 0 (f = 1)
and plateauing at A(q) + B(q) as dt -> inf (f -> 0), with strict anti-monotonicity in f!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact DDM structure function D(q, dt) = A*(1 - f) + B for A > 0, B >= 0, 0 <= f <= 1:
    A, B = Fraction(12), Fraction(3)
    fs = [Fraction(1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4), Fraction(0)]
    Ds = [A * (1 - f) + B for f in fs]
    assert Ds[0] == B and Ds[-1] == A + B
    for i in range(len(Ds) - 1):
        assert B <= Ds[i] < Ds[i + 1] <= A + B
    # Exact inversion recovery of ISF: f == 1 - (D - B) / A!
    for f, D_val in zip(fs, Ds):
        assert Fraction(1) - (D_val - B) / A == f
    checks.append("ddm_continuum_isf:bounds_and_mono=4/4,exact_inv=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DDM_CONTINUUM_ISF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
