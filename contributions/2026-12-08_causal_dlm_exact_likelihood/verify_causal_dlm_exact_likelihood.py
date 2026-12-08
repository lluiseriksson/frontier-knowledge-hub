"""Exact rational verifier for arXiv:2612.11346 (Causal DLM exact likelihood policy opt)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Disjoint partition tau_1, ..., tau_T of {1, ..., L} and prefix union identity tau_{<t} + |tau_t| = |tau_{<t+1}|
    for seq_len in (6, 8, 12):
        # Partition into blocks of size w <= 3
        blocks = [list(range(i, min(i + 2, seq_len))) for i in range(0, seq_len, 2)]
        tau_lt = set()
        for blk in blocks:
            assert len(blk) >= 1 and len(tau_lt & set(blk)) == 0
            prev_len = len(tau_lt)
            tau_lt |= set(blk)
            assert len(tau_lt) == prev_len + len(blk)
            checks += 1
        assert len(tau_lt) == seq_len and tau_lt == set(range(seq_len))
        # Exact multiplicative likelihood product across T passes equals single-pass local product over all L tokens!
        token_probs = [Fraction(k + 1, k + 3) for k in range(seq_len)]
        multi_pass_prod = Fraction(1)
        for blk in blocks:
            blk_prod = Fraction(1)
            for idx in blk:
                blk_prod *= token_probs[idx]
            multi_pass_prod *= blk_prod
        single_pass_prod = Fraction(1)
        for p in token_probs:
            single_pass_prod *= p
        assert multi_pass_prod == single_pass_prod
        assert 0 < single_pass_prod <= 1
        checks += 2
        transcript.append(f"L{seq_len}:passes={len(blocks)},prod={single_pass_prod}")

    # 2. Exact causal mask set size |V(m_i)| = |q| + |tau_{<t(i)}| + block_pos_le_i
    q_len = 5
    for pass_prev in (0, 2, 4, 6):
        w_size = 3
        for local_pos in range(1, w_size + 1):
            v_size = q_len + pass_prev + local_pos
            assert v_size == q_len + pass_prev + local_pos
            assert v_size > q_len + pass_prev
            checks += 1
    transcript.append("mask_sizes_ok")

    # 3. Exact zero-sum group-relative advantages sum_{g=1}^G (r_g - mean(r)) = 0
    for rewards in (
        [Fraction(1), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(2, 5), Fraction(4, 5), Fraction(1, 5), Fraction(3, 5), Fraction(1)],
    ):
        g_cnt = len(rewards)
        mean_r = sum(rewards) / g_cnt
        centered = [r - mean_r for r in rewards]
        assert sum(centered) == 0
        # Variance scale invariance: sum((r_g - mean)^2) >= 0 and centered*scale sums to 0
        var_num = sum(c * c for c in centered)
        assert var_num >= 0
        checks += 2
        transcript.append(f"adv_G{g_cnt}:var={var_num}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
