"""Exact-Q audit for arXiv:2612.02890 (Yexiao He, Hongyi Ke, Junhao Zhao, Bowei Tian, Ang Li et al.):
Statistical priors and dynamical constraints in the backward reconstruction of decaying turbulence:
exact rational verification of viscous ill-posedness in backward-in-time Navier-Stokes reconstruction:
forward viscosity damps wavenumber k per step by factor 1 / (1 + nu*k^2), so backward reconstruction
amplifies measurement error at wavenumber k by exact factor (1 + nu*k^2)^n, which grows strictly
faster at higher wavenumbers k2 > k1 ((1 + nu*k2^2)^n > (1 + nu*k1^2)^n > 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    nu = Fraction(1, 10)
    # Backward amplification factor A(k, n) = (1 + nu*k^2)^n across wavenumbers k = 1, 2, 4, 8 for n = 4 steps:
    ks = [1, 2, 4, 8]
    amps = [(1 + nu * k * k) ** 4 for k in ks]
    for i in range(len(ks) - 1):
        assert 1 < amps[i] < amps[i + 1]
    # High-k blow-up: k=8 amplifies error by (37/5)^4 > 2998x in just 4 steps!
    assert amps[-1] > Fraction(2900)
    checks.append("back_turb_illposed:high_k_amp_mono=3/3,k8_4step_gt2900=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BACK_TURB_ILLPOSED:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
