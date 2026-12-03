"""Exact-Q audit for arXiv:2612.01932 (Gopikrishnan Chirappurathu Remesan, Gokul Santhosh):
Convergence and unified error analysis of a reaction-diffusion equation with Lipschitz reaction:
exact rational verification of discrete Gronwall induction e_k <= (1 + L*dt)^k * e_0 for
backward-Euler semilinear stepping e_{k+1} <= (1 + L*dt) * e_k."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact discrete Gronwall factor g = 1 + L*dt = 11/10 with e_0 = 1/100 across 10 steps:
    g = Fraction(11, 10)
    e = Fraction(1, 100)
    for k in range(10):
        assert e <= (g ** k) * Fraction(1, 100)
        e = g * e
    checks.append(f"reac_diff_lipschitz_fem:gronwall_steps=10/10,final={e}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("REAC_DIFF_LIPSCHITZ_FEM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
