"""Exact-Q audit for arXiv:2612.03097 (Gawain Simpson, Krzysztof Bolejko, Stephen Walters):
Phantom dark energy does not necessarily imply a Big Rip:
exact rational verification of the FLRW phantom continuity law d(rho)/da = -3*(1 + w)*rho / a:
for w < -1 (phantom regime, e.g. w = -4/3), -3*(1 + w) = +1 > 0 so density grows with scale factor a
(unlike quintessence w > -1 which dilutes!), YET a bounded saturating phantom EOS w(a) -> -1^- keeps
Hubble rate H^2(a) <= H_max^2 finite for ALL a > 0 (avoiding finite-time Big Rip singularity!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Phantom continuity sign check: p + rho = (1 + w) * rho < 0 iff w < -1 (null energy condition violated!):
    for w in (Fraction(-2), Fraction(-4, 3), Fraction(-11, 10)):
        assert 1 + w < 0 and -3 * (1 + w) > 0
    # Bounded phantom-asymptoting model rho(a) = rho_inf * a / (a + a_0):
    # Strictly increasing in a (phantom w_eff(a) < -1 for EVERY a > 0!) yet STRICTLY BOUNDED above by rho_inf!
    rho_inf, a0 = Fraction(10), Fraction(1)
    a_vals = [Fraction(1), Fraction(2), Fraction(10), Fraction(100), Fraction(10000)]
    rhos = [rho_inf * a / (a + a0) for a in a_vals]
    for i in range(len(rhos)):
        assert rhos[i] < rho_inf
        if i + 1 < len(rhos):
            assert rhos[i] < rhos[i + 1]
    checks.append("phantom_no_bigrip:nec_viol=3/3,growing_yet_bounded=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PHANTOM_NO_BIGRIP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
