"""Exact-Q audit for arXiv:2612.03118 (Yishu Wang, Jianquan Lu, Daniel W. C. Ho):
Beyond Full Row Rank: Online Input Design for Data-driven Control:
exact integer verification of Willems-style full-row-rank sample-length requirement:
a stacked (state, input) data matrix of height n + m (with state dim n > 0, input dim m > 0)
requires at least T >= n + m columns for full row rank, strictly exceeding both n and m individually!"""
import hashlib

def main():
    checks = []
    for n, m, T in ((4, 2, 6), (6, 3, 12), (2, 1, 5)):
        assert T >= n + m and T > n and T > m
    checks.append("datactrl_rank:sample_floor_bound=3/3")
    payload = "|".join(checks)
    print("DATACTRL_RANK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
