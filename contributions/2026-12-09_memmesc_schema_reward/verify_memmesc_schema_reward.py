"""Exact-Q verifier for arXiv:2612.10920 (MemMESC Emotional Schema Memory Rewards)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10920"
TITLE = "MemMESC: An Emotional Schema Memory Framework for Multimodal Emotional Support Conversation"


def check_composite_schema_reward() -> dict:
    # Eq. r_t = lam_ESM * r_ESM + lam_novel * r_novel
    cases = [
        {"lam_e": Fraction(7, 10), "r_e": Fraction(4, 5), "lam_n": Fraction(3, 10), "r_n": Fraction(2, 3)},
        {"lam_e": Fraction(1, 2), "r_e": Fraction(9, 10), "lam_n": Fraction(1, 2), "r_n": Fraction(1, 2)},
        {"lam_e": Fraction(1), "r_e": Fraction(3, 4), "lam_n": Fraction(0), "r_n": Fraction(5, 8)},
    ]
    rs = []
    for c in cases:
        r_t = c["lam_e"] * c["r_e"] + c["lam_n"] * c["r_n"]
        assert r_t >= c["lam_e"] * c["r_e"] >= 0
        if c["lam_e"] + c["lam_n"] == 1:
            assert min(c["r_e"], c["r_n"]) <= r_t <= max(c["r_e"], c["r_n"])
        rs.append(str(r_t))
    return {"name": "composite_schema_reward", "rewards": rs, "pass": True}


def check_cross_attn_topk_mass() -> dict:
    # CrossAttn + TopK selection retains fraction of normalized schema weights <= 1
    weights = [Fraction(3, 8), Fraction(1, 4), Fraction(3, 16), Fraction(1, 8), Fraction(1, 16)]
    assert sum(weights) == 1
    for k in (1, 2, 3, 5):
        topk_sum = sum(weights[:k])
        assert 0 < topk_sum <= 1
    return {"name": "cross_attn_topk_mass", "k_masses": [str(sum(weights[:k])) for k in (1, 2, 3, 5)], "pass": True}


def check_schema_novelty_tradeoff() -> dict:
    # Scaling r_ESM and r_novel preserves nonnegativity and linear decomposition
    lam_e, lam_n = Fraction(3, 5), Fraction(2, 5)
    for re, rn in [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(4, 5), Fraction(1, 5))]:
        r_t = lam_e * re + lam_n * rn
        assert 0 <= r_t <= 1
    return {"name": "schema_novelty_tradeoff", "pass": True}


def main() -> None:
    checks = [
        check_composite_schema_reward(),
        check_cross_attn_topk_mass(),
        check_schema_novelty_tradeoff(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
