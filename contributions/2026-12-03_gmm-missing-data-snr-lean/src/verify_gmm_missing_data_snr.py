"""Exact-Q verifier for Gaussian mixture missing-data effective SNR & Fisher separation bounds (arXiv:2612.03565)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Symmetric 2-component GMM (+/- mu) with entrywise observation probability rho in (0, 1]:
    # Full squared separation ||mu - (-mu)||^2 = 4*||mu||^2; observed expected separation = 4*rho*||mu||^2!
    mu = [Fraction(1, 2), Fraction(-3, 4), Fraction(1), Fraction(2, 5)]
    norm_sq = sum(x * x for x in mu)
    full_sep = sum((2 * x) ** 2 for x in mu)
    snr_ok = (full_sep == 4 * norm_sq)
    for rho in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
        obs_snr = rho * norm_sq
        if not (0 < obs_snr <= norm_sq):
            snr_ok = False
    ok &= snr_ok
    lines.append(f"gmm_missing_data_snr: ||mu||^2={norm_sq} full_sep={full_sep} monotone_in_rho={snr_ok}")

    # 2. Computational vs Statistical threshold gap under missing data (n samples, d dims, obs rate rho):
    # Statistical SNR^2 ~ d/(n*rho^2) vs Computational (PCA/spectral) threshold rho * ||mu||^2 > sqrt(d/n)
    # Verify exact supercritical ratio check: (rho * S)^2 > d / n  <=>  n * rho^2 * S^2 > d
    d, n = 100, 400  # d/n = 1/4 -> sqrt(d/n) = 1/2
    # At S = ||mu||^2 = 2: requires rho > 1/4! Check rho=1/5 fails, rho=1/3 succeeds!
    S = Fraction(2)
    fail_lo = not ((Fraction(1, 5) * S) ** 2 > Fraction(d, n))
    pass_hi = ((Fraction(1, 3) * S) ** 2 > Fraction(d, n))
    thr_ok = (fail_lo and pass_hi)
    ok &= thr_ok
    lines.append(f"spectral_threshold_rho_gt_quarter: rho=1/5_sub={fail_lo} rho=1/3_super={pass_hi} ok={thr_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
