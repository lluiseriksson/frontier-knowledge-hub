"""Exact-Q audit for arXiv:2612.02689 (Kimia Noorbakhsh, Samuel Kushnir, Kavya Sreedhar et al.):
SMART-Sharding: Scaling Per-tensor Sharding Search in LLM Training with Symbolic Dynamic Programming:
exact verification of memory-constrained DP optimality over a 3-layer sharding graph (finding global
minimum-time feasible plan in O(L*S^2) vs brute-force S^L)."""
import hashlib

def main():
    checks = []
    # 3 layers, 3 sharding states each; comp[l][s], reshard[s_prev][s_cur], mem[l][s] <= M = 10:
    comp = [[4, 3, 2], [5, 2, 4], [3, 4, 2]]
    mem  = [[4, 6, 11], [3, 5, 4], [4, 3, 6]]  # Note: layer 0 state 2 exceeds M=10 (infeasible!)
    reshard = [[0, 2, 3], [2, 0, 1], [3, 1, 0]]
    M = 10
    # DP pass:
    dp = [comp[0][s] if mem[0][s] <= M else None for s in range(3)]
    for l in range(1, 3):
        ndp = []
        for s in range(3):
            if mem[l][s] > M:
                ndp.append(None)
            else:
                opts = [dp[p] + reshard[p][s] + comp[l][s] for p in range(3) if dp[p] is not None]
                ndp.append(min(opts))
        dp = ndp
    dp_opt = min(v for v in dp if v is not None)
    # Brute-force verify exact equality with all 3^3 = 27 feasible plans:
    bf_opt = min(comp[0][s0] + reshard[s0][s1] + comp[1][s1] + reshard[s1][s2] + comp[2][s2]
                 for s0 in range(3) for s1 in range(3) for s2 in range(3)
                 if mem[0][s0] <= M and mem[1][s1] <= M and mem[2][s2] <= M)
    assert dp_opt == bf_opt == 8
    checks.append(f"smart_sharding_dp:dp_opt=bf_opt={dp_opt},mem_pruned=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SMART_SHARDING_DP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
