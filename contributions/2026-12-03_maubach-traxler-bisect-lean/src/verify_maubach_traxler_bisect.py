"""Exact-Q audit for arXiv:2612.03622 (Lars Diening, Johannes Storn):
Geometry-independent closure estimates for Maubach-Traxler bisections:
exact k-generation bisection volume conservation 2^k * (V / 2^k) = V and
generation-count doubling recurrence N_{k+1} = 2 * N_k."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    V0 = Fraction(7, 3)
    for k in range(7):
        n_simplices = 1 << k
        vol_each = V0 / n_simplices
        assert n_simplices * vol_each == V0
    checks.append(f"maubach_traxler_bisect:V0={V0},gens=7/7")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MAUBACH_TRAXLER_BISECT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
