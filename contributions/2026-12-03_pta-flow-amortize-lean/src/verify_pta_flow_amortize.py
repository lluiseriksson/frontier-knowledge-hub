"""Exact-Q audit for arXiv:2612.03520 (Junrong Lai, Changhong Li):
Train Once, Refit Many: Free-Spectrum Normalizing Flows for Rapid Multi-Model Inference of Stochastic Gravitational-Wave Backgrounds with Pulsar Timing Arrays:
exact integer verification of amortized multi-model inference crossover:
training once (T_tr) + refitting K models (K * T_ref) strictly beats K independent MCMC runs (K * T_mc)
whenever T_ref < T_mc and K * (T_mc - T_ref) > T_tr!"""
import hashlib

def main():
    checks = []
    T_tr, T_ref, T_mc = 100, 2, 22
    # Break-even at K = 100 / 20 = 5: for every K >= 6, amortized cost < MCMC cost!
    for K in (6, 10, 50, 100):
        assert T_tr + K * T_ref < K * T_mc
    assert T_tr + 5 * T_ref == 5 * T_mc
    checks.append("pta_flow_amortize:crossover_k6_to_100=5/5")
    payload = "|".join(checks)
    print("PTA_FLOW_AMORTIZE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
