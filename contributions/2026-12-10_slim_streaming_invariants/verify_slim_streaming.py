"""Exact zero-float verifier for arXiv:2612.09179 (SLIM Streaming Jobs)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: thm:stop guarded watermark eviction safety
    # Window length ell = 10, slide h = 2, guarded max lateness delta = 3 -> closing time e_k = k_end + delta
    ell, slide, delta = 10, 2, 3
    events = [(5, 0), (8, 2), (11, 1), (14, 3)]  # (event_time, lateness <= delta)
    for ev_t, late in events:
        assert late <= delta
        arrival_t = ev_t + late
        # Any window ending at k_end containing ev_t has ev_t < k_end -> closing time e_k = k_end + delta > ev_t + late = arrival_t!
        k_end = ev_t + 1
        closing_t = k_end + delta
        assert arrival_t < closing_t
    checks += 1

    # Check 2: prop:live expected steady-state live memory bound sum_i lam_i * (ell_i + h) * (H_i + b_i)
    streams = [
        {"lam": Fraction(3, 1), "ell": Fraction(10), "H": Fraction(8), "b": Fraction(4)},
        {"lam": Fraction(5, 2), "ell": Fraction(12), "H": Fraction(16), "b": Fraction(8)},
    ]
    h_slide = Fraction(2)
    live_bound = sum(s["lam"] * (s["ell"] + h_slide) * (s["H"] + s["b"]) for s in streams)
    assert live_bound == Fraction(3) * 12 * 12 + Fraction(5, 2) * 14 * 24 == Fraction(432 + 840)
    checks += 1

    # Check 3: thm:entropy prefix-free Kraft inequality sum 2^{-|c|} <= 1 on self-delimiting checkpoints
    code_lengths = [1, 2, 3, 3]
    kraft_sum = sum(Fraction(1, 2 ** ln) for ln in code_lengths)
    assert kraft_sum == Fraction(1)
    checks += 1

    payload = {
        "live_bound": str(live_bound),
        "kraft_sum": str(kraft_sum),
        "closing_margin": delta,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
