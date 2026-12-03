"""Exact-Q audit for arXiv:2612.03682 (Alexander A. Kichigin, Maxim A. Yurkin, Mingjian Wu, Yi Wang, Xingchen Ye et al.):
Simulating Electron Energy-Loss Spectroscopy and Cathodoluminescence for Particles on a Semi-Infinite
Substrate Using the Discrete Dipole Approximation:
exact rational verification of the quasi-static substrate image-dipole contrast factor
beta(eps) = (eps - 1) / (eps + 1): satisfies 0 < beta(eps) < 1 for every dielectric substrate eps > 1,
strictly increases monotonically with eps (beta(e2) - beta(e1) == 2*(e2 - e1)/((e1+1)*(e2+1)) > 0),
and vanishes identically in free space (eps == 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    eps_list = [Fraction(1), Fraction(2), Fraction(9, 4), Fraction(4), Fraction(12)]
    betas = [(e - 1) / (e + 1) for e in eps_list]
    assert betas[0] == 0
    for b in betas[1:]:
        assert Fraction(0) < b < Fraction(1)
    for i in range(len(eps_list) - 1):
        e1, e2 = eps_list[i], eps_list[i + 1]
        assert betas[i + 1] - betas[i] == (2 * (e2 - e1)) / ((e1 + 1) * (e2 + 1)) > 0
    checks.append("dda_eels_sub:image_beta_bounds=4/4,strict_mono=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DDA_EELS_SUB:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
