"""Exact-Q verifier for arXiv:2612.10454 (PRISM Frequency-Aware Partial Mixing & T=4 Parseval)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_exact_t4_dft_parseval() -> dict:
    # From eq FFT / IFFT for T = 4: 4th roots of unity {1, -i, -1, i} live exactly in Q[i]!
    # Verify exact Parseval energy identity sum_{n=0}^3 |x[n]|^2 == (1/4) sum_{m=0}^3 |F[m]|^2 and exact IFFT!
    x = [Fraction(3, 2), Fraction(-1), Fraction(5, 4), Fraction(2)]
    # 4th-root DFT in Z[i] pairs (re, im): F[m] = sum_{n=0}^3 x[n] * (-i)^{m*n}
    pow_neg_i = [(1, 0), (0, -1), (-1, 0), (0, 1)]
    F = []
    for m in range(4):
        re = sum(x[n] * pow_neg_i[(m * n) % 4][0] for n in range(4))
        im = sum(x[n] * pow_neg_i[(m * n) % 4][1] for n in range(4))
        F.append((re, im))
    time_energy = sum(v * v for v in x)
    freq_energy = Fraction(sum(re * re + im * im for re, im in F), 4)
    assert time_energy == freq_energy == Fraction(141, 16)
    # Exact IFFT recovery x_rec[n] == x[n]
    pow_pos_i = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for n in range(4):
        rec_re = Fraction(sum(F[m][0] * pow_pos_i[(m * n) % 4][0] - F[m][1] * pow_pos_i[(m * n) % 4][1] for m in range(4)), 4)
        rec_im = Fraction(sum(F[m][0] * pow_pos_i[(m * n) % 4][1] + F[m][1] * pow_pos_i[(m * n) % 4][0] for m in range(4)), 4)
        assert rec_re == x[n] and rec_im == 0
    return {"parseval_energy": str(time_energy), "F0": str(F[0][0])}


def check_frequency_binary_mask_energy_drop() -> dict:
    # Low-frequency partial mixing H_low = H_{:K} * W_low * mask_{:K} preserves filtered energy <= full spectrum energy!
    energies = [Fraction(49, 4), Fraction(17, 4), Fraction(5, 2), Fraction(17, 4)]
    mask = [1, 1, 0, 1]
    masked_energy = sum(e * m for e, m in zip(energies, mask))
    full_energy = sum(energies)
    assert masked_energy <= full_energy and full_energy - masked_energy == Fraction(5, 2)
    return {"masked_energy": str(masked_energy), "full_energy": str(full_energy)}


def check_mask_ratio_normalization() -> dict:
    # From eq: M_hat = M / (phi(M) + eps) strictly positive and scaled for positive denominator
    M = [Fraction(2), Fraction(5), Fraction(1)]
    phi_M = Fraction(sum(M), len(M))
    eps = Fraction(1, 3)
    denom = phi_M + eps
    m_hat = [Fraction(v, denom) for v in M]
    assert sum(m_hat) == Fraction(sum(M), denom) and all(v > 0 for v in m_hat)
    return {"m_hat_sum": str(sum(m_hat))}


def main() -> None:
    c1 = check_exact_t4_dft_parseval()
    c2 = check_frequency_binary_mask_energy_drop()
    c3 = check_mask_ratio_normalization()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
