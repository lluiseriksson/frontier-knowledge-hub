"""Exact-Q audit for arXiv:2612.04111 (Eshwar Puvvada, Zhuoran Gao, Kyoung-Soo Lee, Arjun Dey, Anand Raichoor, Dustin Davis):
ODIN: Stellar Populations in Lyman-alpha Emitters -- A Composite Study across Environments and Redshifts:
exact rational verification of cosmological Ly-alpha wavelength stretching lam_obs = lam_0 * (1 + z):
at z = 2.4 -> lam_obs = 1216 * 34/10 = 4134.4 A; at z = 3.1 -> lam_obs = 1216 * 41/10 = 4985.6 A > 4134.4 A!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lam0 = Fraction(1216)  # Angstrom rest-frame Ly-alpha
    l_24 = lam0 * (1 + Fraction(24, 10))
    l_31 = lam0 * (1 + Fraction(31, 10))
    assert lam0 < l_24 < l_31
    assert l_31 - l_24 == lam0 * Fraction(7, 10)
    checks.append("odin_lya_redshift:z24_vs_z31_exact=2/2")
    payload = "|".join(checks)
    print("ODIN_LYA_REDSHIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
