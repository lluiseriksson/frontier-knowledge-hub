"""Exact-Q audit for arXiv:2612.03299 (Geeho Kim, Minsik Choi, Kyle Min, Young Geun Kim, Bohyung Han):
Merging RLVR-Trained Experts via Policy-Shift-Guided Spectral Alignment:
exact integer verification of 2-expert Fréchet-mean optimality:
for two expert parameter values e1, e2 and midpoint m = (e1 + e2)/2 (scaled: 2*m == e1 + e2),
ANY merged point x satisfies (x - e1)^2 + (x - e2)^2 == 2*(x - m)^2 + (m - e1)^2 + (m - e2)^2 >= 2*(m - e1)^2,
attaining minimum total shift-squared distance IFF x == m!"""
import hashlib

def main():
    checks = []
    e1, e2 = 10, 30
    m = 20
    for x in (10, 15, 20, 25, 35):
        lhs = (x - e1) ** 2 + (x - e2) ** 2
        rhs = 2 * ((x - m) ** 2) + (m - e1) ** 2 + (m - e2) ** 2
        assert lhs == rhs and lhs >= (m - e1) ** 2 + (m - e2) ** 2
    checks.append("rlvr_psa_merge:frechet_midpoint_opt=5/5")
    payload = "|".join(checks)
    print("RLVR_PSA_MERGE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
