"""Exact-Q verifier for coherent Normal-Normal Bayesian precision additivity & sequential-vs-batch invariance (arXiv:2612.02128)."""
from fractions import Fraction
import hashlib

def bayes_update(tau0, mu0, tau_obs, x_obs):
    tau1 = tau0 + tau_obs
    mu1 = (tau0 * mu0 + tau_obs * x_obs) / tau1
    return tau1, mu1

def main():
    lines = []
    ok = True

    # 1. Exact coherence (associativity / commutativity) of sequential vs batch Bayesian evidence synthesis:
    # Prior (tau0, mu0) updated sequentially by Group 1 (tau1, x1) then Group 2 (tau2, x2)
    # MUST match Group 2 then Group 1 AND single pooled batch update!
    tau0, mu0 = Fraction(1, 2), Fraction(2)
    g1 = (Fraction(3), Fraction(6))
    g2 = (Fraction(5, 2), Fraction(10))

    t12, m12 = bayes_update(*bayes_update(tau0, mu0, *g1), *g2)
    t21, m21 = bayes_update(*bayes_update(tau0, mu0, *g2), *g1)
    t_batch = tau0 + g1[0] + g2[0]
    m_batch = (tau0 * mu0 + g1[0] * g1[1] + g2[0] * g2[1]) / t_batch

    coh_ok = (t12 == t21 == t_batch == Fraction(6) and m12 == m21 == m_batch == Fraction(22, 3))
    ok &= coh_ok
    lines.append(f"coherent_evidence_synthesis: tau={t_batch} mu={m_batch} seq12_eq_seq21_eq_batch={coh_ok}")

    # 2. Exact posterior shrinkage between prior mean and data mean + strict variance reduction
    tau_p, mu_p = bayes_update(tau0, mu0, g1[0], g1[1])
    var0, var_p = Fraction(1) / tau0, Fraction(1) / tau_p
    shr_ok = (mu0 < mu_p < g1[1] and var_p < var0 and mu_p == Fraction(38, 7))
    ok &= shr_ok
    lines.append(f"posterior_shrinkage: mu0={mu0} < mu_p={mu_p} < x1={g1[1]} var_drop={var0}->{var_p} ok={shr_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
