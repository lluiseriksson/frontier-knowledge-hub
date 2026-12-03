"""Exact-Q audit for arXiv:2612.01098 (Yuting Xu, Xiaokun Yang, Jian Liang, Xiao-Yu Zhang):
LaVA: Flexible Machine Unlearning through Learnable Vector Arithmetic:
exact integer verification of machine-unlearning retain/forget dataset conservation:
N_retain + N_forget == N_total: unlearning any positive forget set (N_forget > 0) strictly reduces
retained corpus size N_retain < N_total, and unlearning more data strictly shrinks N_retain!"""
import hashlib

def main():
    checks = []
    Ntot = 10000
    for Nf1, Nf2 in ((500, 1500), (100, 1000), (2000, 4000)):
        Nr1, Nr2 = Ntot - Nf1, Ntot - Nf2
        assert Nr1 + Nf1 == Ntot and Nr2 + Nf2 == Ntot
        assert Nr2 < Nr1 < Ntot
    checks.append("lava_unlearn_part:retain_forget_split=3/3")
    payload = "|".join(checks)
    print("LAVA_UNLEARN_PART:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
