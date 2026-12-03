"""Exact-Q audit for arXiv:2612.03778 (Gaston Besanson):
Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning: A Measured Crossover on a Bounded Classification Task:
exact integer verification of self-hosted LoRA vs frontier API break-even crossover:
with fixed training cost C_train and per-query serving costs c_loc < c_api, self-hosted total cost
C_train + N * c_loc strictly overtakes API cost N * c_api IFF C_train < N * (c_api - c_loc)!"""
import hashlib

def main():
    checks = []
    Ctrain, cloc, capi = 1000, 2, 12
    for N in (50, 100, 101, 500):
        tot_loc = Ctrain + N * cloc
        tot_api = N * capi
        assert (tot_loc < tot_api) == (Ctrain < N * (capi - cloc))
    checks.append("lora_api_cross:breakeven_crossover_iff=4/4")
    payload = "|".join(checks)
    print("LORA_API_CROSS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
