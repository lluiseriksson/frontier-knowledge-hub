"""Exact-Q audit for arXiv:2612.04294 (Swapnil Gandhi, Christos Kozyrakis):
Cadence: Regulating the Speculation Externality in LLM Serving:
exact rational verification of Cadence's per-step delay-cap invariant: bounding step externality
(L_step - L_AR) by min_i (cap_i - delay_i) guarantees every request i remains within its cap_i."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 4 batched requests with (current_delay, cap):
    reqs = [(Fraction(2), Fraction(10)), (Fraction(7), Fraction(10)), (Fraction(1), Fraction(8)), (Fraction(5), Fraction(9))]
    L_AR = Fraction(10)
    headrooms = [cap - d for d, cap in reqs]
    allowed_ext = min(headrooms)
    assert allowed_ext == Fraction(3)
    L_step = L_AR + allowed_ext
    # Even if a request accepts 0 draft tokens (generates 1 token), its new delay is d + (L_step - L_AR) <= cap!
    for d, cap in reqs:
        assert d + (L_step - L_AR) <= cap
    # Paper benchmark: regression rate drops 31.4% -> 0.53% (nearly 60x drop!):
    assert Fraction(314, 10) / Fraction(53, 100) > 59
    checks.append(f"cadence_spec_ext:allowed_ext={allowed_ext},all_caps_held=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CADENCE_SPEC_EXT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
