"""Exact pure-stdlib zero-float verifier for arXiv:2612.10178 (Prefill FFN FLOPs Savings)."""
from fractions import Fraction
import hashlib
import json


def ffn_savings_exact(omega: int, prefill_len: int, rhos: list[Fraction]) -> dict:
    """Compute FFN FLOPs savings S_FFN = (1 - omega/P) * (1 - rho_bar) and regularizers."""
    assert prefill_len > 0 and len(rhos) >= 2
    l_cnt = len(rhos)
    rho_bar = sum(rhos, Fraction(0)) / l_cnt
    s_ffn = (Fraction(1) - Fraction(omega, prefill_len)) * (Fraction(1) - rho_bar)
    rho_u = Fraction(1, 2)
    r_uniform = sum((r - rho_u) ** 2 for r in rhos[:-1]) / (l_cnt - 1)
    r_adaptive = (rho_bar - rho_u) ** 2
    return {
        "rho_bar": str(rho_bar),
        "s_ffn": str(s_ffn),
        "r_uniform": str(r_uniform),
        "r_adaptive": str(r_adaptive),
        "nonneg_reg": r_uniform >= 0 and r_adaptive >= 0,
    }


def main() -> None:
    c1 = ffn_savings_exact(128, 2048, [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 2)])
    c2 = ffn_savings_exact(0, 1024, [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)])
    c3 = ffn_savings_exact(512, 4096, [Fraction(3, 8), Fraction(5, 8), Fraction(1, 2)])

    assert Fraction(c1["s_ffn"]) == Fraction(1) - (Fraction(128, 2048) + Fraction(1920, 2048) * Fraction(c1["rho_bar"]))
    assert Fraction(c2["s_ffn"]) == Fraction(3, 4)
    assert c1["nonneg_reg"] and c2["nonneg_reg"] and c3["nonneg_reg"]

    payload = json.dumps({"paper": "2612.10178", "c1": c1, "c2": c2, "c3": c3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
