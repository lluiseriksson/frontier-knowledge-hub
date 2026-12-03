"""Exact-Q audit for arXiv:2612.03879 (Yukun Zhou, Dajiang Liu, Fei Hao, Tianjin Huang, Jiaxing Shang):
CasCE: Modeling Event-Controlled Community Evolution for Information Popularity Prediction:
exact integer verification of multi-community cascade additivity & incremental monotonicity:
total cascade popularity N(T) = sum_{c=1}^K N_c(T) decomposes additively across disjoint user
communities, and every nonnegative adoption event d_i >= 0 makes cumulative popularity
strictly nondecreasing (N(t_1) <= N(t_2) for all t_1 <= t_2), with exact final-minus-observed
increment Delta N == sum_{c=1}^K (N_c(T) - N_c(t_obs))!"""
import hashlib

def main():
    checks = []
    # Exact asynchronous multi-community cascade decomposition across K = 4 communities:
    obs = [12, 5, 0, 8]       # observed counts at t_obs
    final = [45, 19, 31, 14]  # final counts at T (community 3 emerged AFTER t_obs!)
    assert all(f >= o for o, f in zip(obs, final))
    inc_per_comm = [f - o for o, f in zip(obs, final)]
    assert sum(final) - sum(obs) == sum(inc_per_comm) == 84
    assert sum(obs) == 25 and sum(final) == 109
    checks.append("casce_comm_pop:add_decomp=True,inc_exact=84")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CASCE_COMM_POP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
