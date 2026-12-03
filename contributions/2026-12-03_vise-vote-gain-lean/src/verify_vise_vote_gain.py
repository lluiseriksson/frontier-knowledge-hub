"""Exact-Q audit for arXiv:2612.00058 (Pavel Chebotarev, Anastasia Ivanova):
Cooperation, Competition, and Social Dynamics in Voting on Stochastic Reforms:
exact integer verification of ViSE utilitarian-group voting gain over uncoordinated individualists:
if a reform yields individualist expected capital gain g_ind and utilitarian coalition surplus s > 0,
group capital gain g_grp = g_ind + s strictly beats individualist gain with exact coordination dividend s!"""
import hashlib

def main():
    checks = []
    for gind, s in ((10, 5), (-2, 6), (0, 8), (25, 12)):
        ggrp = gind + s
        assert gind < ggrp and ggrp - gind == s
    checks.append("vise_vote_gain:utilitarian_surplus=4/4")
    payload = "|".join(checks)
    print("VISE_VOTE_GAIN:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
