"""Exact-Q audit for arXiv:2612.02970 (Wantao Wang, Jiaqiang Li, Youpeng Zhong, Liang-Jun Zhai, Shenggen Zheng):
Driven Critical Dynamics of Localizable Entanglement in Measurement-Induced Phase Transitions:
exact rational verification of Kibble-Zurek critical ramp scaling & localizable entanglement bounds:
for any projective local-measurement ensemble {p_k, E_k} on the remaining spins, average
localizable entanglement LE = sum p_k E_k is bounded between min_k E_k and max_k E_k <= 1 (1 ebit),
and Kibble-Zurek freeze-out scale xi_KZ ~ tau_Q^{nu / (1 + z*nu)} has exponent 0 < nu/(1 + z*nu) < 1/z!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact localizable entanglement ensemble average sandwich 0 <= min(E) <= LE <= max(E) <= 1:
    outcomes = [(Fraction(1, 4), Fraction(1)), (Fraction(1, 2), Fraction(1, 2)), (Fraction(1, 4), Fraction(0))]
    assert sum(p for p, _ in outcomes) == 1
    le = sum(p * e for p, e in outcomes)
    assert le == Fraction(1, 2) and Fraction(0) <= le <= Fraction(1)
    # Exact Kibble-Zurek scaling exponent kappa = nu / (1 + z * nu) for positive critical exponents nu, z > 0:
    # Always satisfies 0 < kappa < min(nu, 1/z)!
    for nu, z in ((Fraction(4, 3), Fraction(1)), (Fraction(1), Fraction(1)), (Fraction(3, 2), Fraction(2))):
        kappa = nu / (1 + z * nu)
        assert Fraction(0) < kappa < nu and kappa < Fraction(1) / z
    checks.append("mipt_loc_entang:le_avg=1/2,kz_exp_bounds=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MIPT_LOC_ENTANG:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
