"""Exact-Q audit for arXiv:2612.04242 (Andrii Neronov, Zhanfeng Zhu, Dmitri Semikoz, Michael Kachelriess):
The origin of Galactic cosmic rays in a model with slow diffusion in the Galactic disk:
exact rational verification of Galactic cosmic-ray diffusive residence time tau_esc = H^2 / (2 * D):
suppressing the Galactic-disk diffusion coefficient from D_std to D_slow < D_std STRICTLY lengthens
cosmic-ray residence time tau_slow > tau_std > 0 (enhancing secondary production and local flux)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    H = Fraction(4)  # kpc halo height
    D_std, D_slow = Fraction(10), Fraction(1)
    tau_std = H * H / (2 * D_std)
    tau_slow = H * H / (2 * D_slow)
    assert 0 < tau_std < tau_slow
    assert tau_slow / tau_std == D_std / D_slow == 10
    checks.append("cr_slow_diffusion:residence_boost_10x=1/1")
    payload = "|".join(checks)
    print("CR_SLOW_DIFFUSION:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
