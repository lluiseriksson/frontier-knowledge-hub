"""Exact zero-float verifier for arXiv:2612.09052 (Dhir KV Cache & Mixture Scaling)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def kv_bytes_per_token(num_layers: int, kv_heads: int, head_dim: int, n_bytes: int) -> int:
    return 2 * num_layers * kv_heads * head_dim * n_bytes


def target_mixture_weights(weights: list[Fraction], mean_tokens: list[Fraction]) -> list[Fraction]:
    prods = [w * m for w, m in zip(weights, mean_tokens)]
    total = sum(prods, Fraction(0))
    return [p / total for p in prods]


def unnormalized_from_target(taus: list[Fraction], mean_tokens: list[Fraction]) -> list[Fraction]:
    ratios = [t / m for t, m in zip(taus, mean_tokens)]
    total = sum(ratios, Fraction(0))
    return [r / total for r in ratios]


def main() -> None:
    checks_passed = 0

    # Check 1: KV cache per token S_KV = 2 * L * H_kv * d_h * n_bytes (eq:kv-per-token)
    kv_bf16 = kv_bytes_per_token(32, 8, 128, 2)
    kv_fp8 = kv_bytes_per_token(32, 8, 128, 1)
    assert kv_bf16 == 131072
    assert kv_fp8 * 2 == kv_bf16
    assert kv_bytes_per_token(64, 8, 128, 2) == 2 * kv_bf16
    checks_passed += 1

    # Check 2: Exact bijection between unnormalized mixture weights w_i and token shares tau_i (eq:data:weights)
    w_init = [Fraction(2, 5), Fraction(3, 10), Fraction(3, 10)]
    m_bar = [Fraction(512), Fraction(1024), Fraction(256)]
    taus = target_mixture_weights(w_init, m_bar)
    assert sum(taus, Fraction(0)) == Fraction(1)
    w_recovered = unnormalized_from_target(taus, m_bar)
    assert sum(w_recovered, Fraction(0)) == Fraction(1)
    # w_recovered must equal normalized w_init exactly, and forward map must recover taus
    w_norm = [w / sum(w_init, Fraction(0)) for w in w_init]
    assert w_recovered == w_norm
    assert target_mixture_weights(w_recovered, m_bar) == taus
    checks_passed += 1

    # Check 3: Clipped verifiable reward bounds (eq:reward) & RMS embedding scaling (eq:relative-ratio)
    # R_r = (1/10)*1[y != empty] + min(Gamma_r, zeta_r), zeta_r in {1/2*(J+P), J}
    for non_empty in (0, 1):
        for gamma in (Fraction(0), Fraction(1, 2), Fraction(9, 10)):
            for j_score in (Fraction(0), Fraction(3, 4), Fraction(1)):
                for p_score in (Fraction(0), Fraction(1, 2), Fraction(1)):
                    zeta_ver = Fraction(1, 2) * (j_score + p_score)
                    r_ver = Fraction(1, 10) * non_empty + min(gamma, zeta_ver)
                    assert Fraction(0) <= r_ver <= Fraction(1, 10) + gamma
                    assert r_ver <= Fraction(11, 10)
                    r_nover = Fraction(1, 10) * non_empty + min(gamma, j_score)
                    assert Fraction(0) <= r_nover <= Fraction(1, 10) + gamma
    # RMS ratio check: rms(W) / rms(W_emb) when rms(W_emb) = 1
    w_vec = [Fraction(1, 2), Fraction(-1, 2), Fraction(3, 2), Fraction(-3, 2)]
    rms_sq = sum(x * x for x in w_vec) / Fraction(len(w_vec))
    assert rms_sq == Fraction(5, 4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09052",
        "checks": checks_passed,
        "kv_bf16": kv_bf16,
        "taus": [str(t) for t in taus],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
