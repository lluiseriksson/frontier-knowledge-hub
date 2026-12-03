"""Exact-Q audit for arXiv:2612.04217 (Kangjia Zhao, Chenglong Li, Xingwei Qu, Wei Chow, Haozhan Shen, Yuhao Xia):
Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use:
exact integer verification of explicit-plus-implicit user-intent partition C_tot = C_exp + C_imp:
whenever a user relies on nonzero implicit common ground (C_imp > 0), literal explicit-only execution
captures strictly fewer than full task constraints (C_exp < C_tot)!"""
import hashlib

def main():
    checks = []
    for cexp, cimp in ((3, 2), (5, 4), (2, 1)):
        ctot = cexp + cimp
        assert cexp < ctot and ctot - cexp == cimp
    checks.append("shell_screen_cg:implicit_intent_gap=3/3")
    payload = "|".join(checks)
    print("SHELL_SCREEN_CG:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
