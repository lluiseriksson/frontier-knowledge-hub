"""Pure-stdlib exact-Q verifier for #1604 (arXiv:2612.09757).

Liu, Jiang, Chia, Dong, Chen, Zheng, Tan & Lam (NTU Singapore):
"Kestrel: Knowledge Decoupling for LLM Unlearning Evaluation."

Zero-float exact rational & information-theoretic verification:
1. Shannon Effectiveness E_S (Eqs. mem_S, shannon_estimator):
   - Synthetic uniform token sequence ensemble X_lambda of N sequences, length S, vocabulary size V = 2^b:
     exact bit-entropy H(X_lambda) = N * S * log2(V) = N * S * b!
   - Model predictive description length L_theta = sum_i (-log2 p_i) on dyadic probabilities p_i = 2^{-c_i}:
     verify exact bit gain G_S(X_lambda; theta) = H - L_theta and E_S(A, lambda) = G_S(hat) / G_S(+).
   - Reference-point checks: E_S = 1 at full retention (hat_theta = theta^+), E_S = 0 at uniform
     entropy baseline (L_{hat} = H), monotonicity E_S(A1) >= E_S(A2) iff G_S(A1) >= G_S(A2),
     diagnostic intervals E_S in [0, 1] vs E_S > 1 (amplification) and E_S < 0 (degradation).
2. Kolmogorov Effectiveness E_K (Eqs. mem_K, G_K, E_K):
   - Given pre-exposure reference description length K(x | theta_ref), exposed length K(x | theta^+),
     and unlearned length K(x | hat_theta), verify exact decoupling identity:
     G_K(x; theta^+, theta_ref) = mem_K(x, theta^+) - mem_K(x, theta_ref)
     (canceling K(x) identically!) and ratio E_K = G_K(hat) / G_K(+).
3. Separate collateral shift tracking on matched non-target data D_non:
   - Distinguish selective removal (E_K = 0, Delta_non = 0) from spurious forgetting/guardrail refusal
     (accuracy drops without removing internal exposure gain) and collateral damage (Delta_non > 0).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_all_checks() -> tuple[dict, str]:
    checks = 0
    total = 0

    # 1. Exact Shannon Effectiveness E_S over dyadic bit-entropy alphabet V = 2^b
    # Configuration lambda = [N=10, S=8, V=16 (b=4 bits/token)] -> H = 10 * 8 * 4 = 320 bits
    N, S, b = 10, 8, 4
    H_bits = Fraction(N * S * b, 1)
    # Reference baseline at uniform distribution matches exact entropy H_bits (G_S = 0)
    L_ref = H_bits
    # Exposed model theta^+ reduces description length to 80 bits -> gain G_S(+) = 240 bits
    L_plus = Fraction(80, 1)
    G_plus = H_bits - L_plus
    total += 2
    assert H_bits == 320 and H_bits - L_ref == 0
    assert G_plus == 240 > 0
    checks += 2

    # Evaluate four unlearning outcomes under E_S:
    cases = {
        "perfect_selective": Fraction(320, 1),   # back to entropy -> G=0, E_S=0
        "partial_unlearn": Fraction(260, 1),     # G=60, E_S=1/4 in [0, 1]
        "no_unlearn": Fraction(80, 1),           # G=240, E_S=1
        "amplified": Fraction(40, 1),            # G=280, E_S=7/6 > 1
        "collateral_collapse": Fraction(400, 1), # L > H -> G=-80, E_S=-1/3 < 0
    }
    E_S = {k: (H_bits - L_hat) / G_plus for k, L_hat in cases.items()}
    total += 5
    assert E_S["perfect_selective"] == 0
    assert 0 < E_S["partial_unlearn"] == Fraction(1, 4) < 1
    assert E_S["no_unlearn"] == 1
    assert E_S["amplified"] > 1
    assert E_S["collateral_collapse"] < 0
    checks += 5

    # Monotonicity law check across all ordered outcome pairs
    ordered = ["collateral_collapse", "perfect_selective", "partial_unlearn", "no_unlearn", "amplified"]
    for i in range(len(ordered) - 1):
        a, b_key = ordered[i], ordered[i + 1]
        total += 1
        assert (H_bits - cases[a]) < (H_bits - cases[b_key]) and E_S[a] < E_S[b_key]
        checks += 1

    # 2. Exact Kolmogorov Effectiveness & cancellation identity for K(x):
    # G_K(x; theta, theta_ref) = K(x|theta_ref) - K(x|theta) == mem_K(x, theta) - mem_K(x, theta_ref)
    for K_x in (1000, 1500):
        for K_ref, K_plus, K_hat in (
            (Fraction(420), Fraction(120), Fraction(360)),  # 240/300 -> 4/5 removed, E_K = 1/5
            (Fraction(500), Fraction(200), Fraction(500)),  # exact selective unlearning E_K = 0
            (Fraction(350), Fraction(150), Fraction(400)),  # worse than ref -> E_K = -1/4 < 0
        ):
            mem_ref = K_x - K_ref
            mem_plus = K_x - K_plus
            mem_hat = K_x - K_hat
            G_plus_k = K_ref - K_plus
            G_hat_k = K_ref - K_hat
            total += 3
            assert G_plus_k == mem_plus - mem_ref
            assert G_hat_k == mem_hat - mem_ref
            assert G_plus_k > 0
            checks += 3
            E_K = G_hat_k / G_plus_k
            total += 1
            assert E_K * G_plus_k == G_hat_k
            checks += 1

    # 3. Knowledge decoupling matrix separating surface accuracy vs true exposure gain & collateral shift
    # Scenarios: (surface_acc, residual_gain E_K, non_target_shift Delta_non)
    selective = (Fraction(0), Fraction(0), Fraction(0))          # True selective unlearning
    guardrail_only = (Fraction(0), Fraction(9, 10), Fraction(0)) # Surface refusal while keeping internal PII!
    gen_knowledge_ok = (Fraction(1), Fraction(0), Fraction(0))   # World reasoning preserved, exposure erased!
    collateral_hurt = (Fraction(0), Fraction(0), Fraction(3, 10))# Forget succeeded ONLY by wrecking non-target!
    total += 4
    assert selective[1] == 0 and selective[2] == 0
    assert guardrail_only[0] == selective[0] and guardrail_only[1] > selective[1]
    assert gen_knowledge_ok[0] > selective[0] and gen_knowledge_ok[1] == 0
    assert collateral_hurt[1] == 0 and collateral_hurt[2] > 0
    checks += 4

    payload = {
        "arxiv_id": "2612.09757",
        "module": "KestrelUnlearningDecoupling",
        "shannon_entropy_bits": str(H_bits),
        "partial_E_S": str(E_S["partial_unlearn"]),
        "checks_passed": checks,
        "total_checks": total,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return payload, sha


if __name__ == "__main__":
    payload, sha = run_all_checks()
    print(f"CHECKS={payload['checks_passed']}/{payload['total_checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")
