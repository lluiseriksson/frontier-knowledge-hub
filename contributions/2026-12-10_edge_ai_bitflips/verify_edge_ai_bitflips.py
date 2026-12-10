"""Exact zero-float verifier for arXiv:2612.09186 (Edge AI Bit Flips)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:smem & eq:cov exact covariance identity S_mem == S_ten + Cov(|T|, s(T)) / E[|T|]
    sizes = [Fraction(64), Fraction(256), Fraction(1024), Fraction(128)]
    sens = [Fraction(1, 20), Fraction(3, 40), Fraction(1, 10), Fraction(1, 50)]
    L = len(sizes)
    s_ten = sum(sens) / L
    e_size = sum(sizes) / L
    s_mem = sum(t * s for t, s in zip(sizes, sens)) / sum(sizes)
    cov_ts = sum((t - e_size) * (s - s_ten) for t, s in zip(sizes, sens)) / L
    assert s_mem == s_ten + cov_ts / e_size
    checks += 1

    # Check 2: eq:split S_ten = (1/2)*(sW + sb) & S_mem = (1 - beta)*sW + beta*sb bounds
    sW = Fraction(3, 25)
    sb = Fraction(1, 50)
    s_ten_split = Fraction(1, 2) * (sW + sb)
    for beta in [Fraction(3, 5), Fraction(4, 5), Fraction(9, 10)]:
        s_mem_split = (1 - beta) * sW + beta * sb
        assert min(sW, sb) <= s_mem_split <= max(sW, sb)
        # When sb <= sW and beta >= 1/2, memory weighting puts more mass on sb => s_mem <= s_ten!
        assert s_mem_split <= s_ten_split
    checks += 1

    # Check 3: eq:kstar quantization threshold k >= k* <=> 2^k >= 255 * sigma_out / (sigma_in * sigma_w)
    sig_in, sig_w, sig_out = Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)
    rhs_ratio = Fraction(255) * sig_out / (sig_in * sig_w)  # 255 * (1/8) / (1/8) = 255!
    assert (2 ** 8) == 256 >= rhs_ratio and (2 ** 7) == 128 < rhs_ratio
    checks += 1

    payload = {
        "s_mem": str(s_mem),
        "cov_ts": str(cov_ts),
        "rhs_ratio": str(rhs_ratio),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
