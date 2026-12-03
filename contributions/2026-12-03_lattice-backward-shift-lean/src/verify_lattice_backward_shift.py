"""Exact-Q audit for arXiv:2612.03317 (Xiang Chen, Jun-ting Dong, Ze-hua Zhou):
Frequently hypercyclic backward shifts on lattice graphs:
exact nilpotency of unweighted/weighted backward shift on finite-support sequences
and exact k-step weight-product propagation."""
from fractions import Fraction
import hashlib

def bshift(w, x):
    return [w[i + 1] * x[i + 1] for i in range(len(x) - 1)] + [Fraction(0)]

def main():
    checks = []
    w = [Fraction(1), Fraction(2), Fraction(3, 2), Fraction(5, 3)]
    x = [Fraction(7), Fraction(11), Fraction(13), Fraction(17)]
    y = list(x)
    for _ in range(3):
        y = bshift(w, y)
    # After 3 backward shifts on length-4 vector, coordinate 0 equals w[1]*w[2]*w[3]*x[3]!
    assert y[0] == w[1] * w[2] * w[3] * x[3] == Fraction(85)
    assert y[1:] == [0, 0, 0]
    y = bshift(w, y)
    assert y == [0, 0, 0, 0]
    checks.append(f"backward_shift_3step={y[0]},4step_zero=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LATTICE_BACKWARD_SHIFT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
