"""Exact-Q audit for arXiv:2612.03654 (Qianglin Wen, Xiangkun Wu, Ting Li, Niansheng Tang, Chengchun Shi, Yingying Zhang):
Dynamic Subsidy Allocation with Budget-Feasible Stochastic Policies and Reliable Reinforcement Learning:
exact integer verification of multi-city shared subsidy budget feasibility:
for 3-city subsidies s1 + s2 + s3 <= B, raising city 1's subsidy from s1 to s1' > s1 (keeping total <= B)
strictly shrinks remaining unassigned reserve budget B - (s1' + s2 + s3) < B - (s1 + s2 + s3)!"""
import hashlib

def main():
    checks = []
    B = 1000
    for s1, s1p, s2, s3 in ((200, 350, 300, 250), (100, 400, 200, 400), (50, 150, 100, 100)):
        r1 = B - (s1 + s2 + s3)
        r2 = B - (s1p + s2 + s3)
        assert r2 < r1 and r1 - r2 == s1p - s1
    checks.append("subsidy_budget:multicity_reserve_law=3/3")
    payload = "|".join(checks)
    print("SUBSIDY_BUDGET:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
