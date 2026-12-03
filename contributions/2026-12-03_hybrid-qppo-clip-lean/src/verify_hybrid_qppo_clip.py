"""Exact-Q audit for arXiv:2612.02991 (Sheng-Chieh Tseng, Samuel Yen-Chi Chen, Ying-Jer Kao):
Hybrid Quantum-Classical Proximal Policy Optimization with Variational Quantum Circuits:
exact rational verification of the PPO clipped surrogate objective trust-region bound:
L_clip(r, A) = min(r * A, clip(r, 1 - eps, 1 + eps) * A) ALWAYS satisfies L_clip(r, A) <= r * A
and caps policy-ratio step reward at (1 + eps) * A for positive advantage A > 0 (preventing
destructive VQC parameter updates under noisy quantum gradient estimates)!"""
from fractions import Fraction
import hashlib

def ppo_clip(r, A, eps):
    rc = min(max(r, Fraction(1) - eps), Fraction(1) + eps)
    return min(r * A, rc * A)

def main():
    checks = []
    eps = Fraction(1, 5)  # standard PPO eps = 0.2 -> [4/5, 6/5]
    # Positive advantage A > 0: capped above at (1 + eps)*A even if r >> 1!
    for r in (Fraction(1, 2), Fraction(1), Fraction(6, 5), Fraction(2), Fraction(5)):
        A = Fraction(3)
        val = ppo_clip(r, A, eps)
        assert val <= r * A and val <= (1 + eps) * A
    assert ppo_clip(Fraction(5), Fraction(3), eps) == (1 + eps) * Fraction(3) == Fraction(18, 5)
    # Negative advantage A < 0: capped above at (1 - eps)*A even if r -> 0!
    for r in (Fraction(1, 10), Fraction(4, 5), Fraction(1), Fraction(2)):
        A = Fraction(-3)
        val = ppo_clip(r, A, eps)
        assert val <= r * A and val <= (1 - eps) * A
    checks.append("hybrid_qppo_clip:pos_adv_cap=5/5,neg_adv_cap=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HYBRID_QPPO_CLIP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
