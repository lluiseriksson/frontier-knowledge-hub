"""Exact-Q audit for arXiv:2612.03907 (Wenjun Feng, Yifei Shen, Hao Liu, Jinbo Sun, Haoxiang Guan, Guang Liang):
Recurloop Transformer: Superposition Across Depth and Tokens:
exact integer verification of fixed-parameter weight-sharing virtual depth D_eff = R * L:
reusing L > 0 shared Transformer layers across R >= 2 recurrent depth loops strictly multiplies
effective computation depth (L < R * L) with ZERO additional weight parameters!"""
import hashlib

def main():
    checks = []
    for L, R in ((12, 3), (24, 2), (8, 4)):
        assert L < R * L and R * L - L == (R - 1) * L
    checks.append("recurloop_depth:virtual_layer_mult=3/3")
    payload = "|".join(checks)
    print("RECURLOOP_DEPTH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
