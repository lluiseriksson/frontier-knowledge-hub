"""Exact-Q verifier for 2x2/3x3 Birkhoff-von Neumann bistochastic random assignment & pairwise efficiency (arXiv:2612.03045)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. 2x2 Birkhoff-von Neumann convex decomposition: [[p, 1-p], [1-p, p]] = p*I + (1-p)*Swap
    bvn_ok = True
    for p in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 5), Fraction(1)]:
        M = [[p, 1 - p], [1 - p, p]]
        row_sums = [sum(r) for r in M]
        col_sums = [M[0][j] + M[1][j] for j in range(2)]
        recomp = [[p * (1 if i == j else 0) + (1 - p) * (1 if i != j else 0) for j in range(2)] for i in range(2)]
        if not (row_sums == [1, 1] and col_sums == [1, 1] and M == recomp):
            bvn_ok = False
    ok &= bvn_ok
    lines.append(f"birkhoff_2x2_bistochastic_decomposition={bvn_ok}")

    # 2. Equal Treatment of Equals (ETE) under Random Serial Dictatorship (RSD) on 3 identical-preference agents:
    # Over all 3! = 6 priority orders, every agent gets each object with exact probability 2/6 = 1/3!
    perms = [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)]
    alloc = [[Fraction(0) for _ in range(3)] for _ in range(3)]
    for perm in perms:
        # Each agent in priority order picks top remaining object 0, then 1, then 2
        for obj, ag in enumerate(perm):
            alloc[ag][obj] += Fraction(1, 6)
    ete_ok = all(alloc[i][j] == Fraction(1, 3) for i in range(3) for j in range(3))
    ok &= ete_ok
    lines.append(f"rsd_3agent_equal_treatment_of_equals_all_third={ete_ok}")

    # 3. Pairwise efficiency: if agent 1 prefers obj 2 (u12=5 > u11=2) and agent 2 prefers obj 1 (u21=6 > u22=3),
    # swapping strictly improves both utilities and raises utilitarian welfare 5 -> 11!
    u11, u12, u21, u22 = Fraction(2), Fraction(5), Fraction(6), Fraction(3)
    pe_ok = (u12 > u11 and u21 > u22 and (u12 + u21) - (u11 + u22) == Fraction(6) > 0)
    ok &= pe_ok
    lines.append(f"pairwise_efficiency_strict_swap_gain={pe_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
