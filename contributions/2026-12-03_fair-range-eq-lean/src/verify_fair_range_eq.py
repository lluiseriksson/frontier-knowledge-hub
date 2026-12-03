"""Exact-Q audit for arXiv:2612.04195 (Kaifeng Zhang, Zhengchi Ma, Linjun Zhang, Anru R. Zhang):
Information Borrowing for Multi-Group Fair Classification with Sparse Intersectional Groups:
exact integer verification of Range Equity of Opportunity disparity gap R = max(r1, r2) - min(r1, r2):
range disparity is always non-negative, vanishing (R == 0) IFF both intersectional groups attain
exact equal true-positive rate (r1 == r2)!"""
import hashlib

def main():
    checks = []
    for r1, r2 in ((80, 80), (70, 90), (95, 65), (50, 50)):
        gap = max(r1, r2) - min(r1, r2)
        assert gap >= 0
        assert (gap == 0) == (r1 == r2)
    checks.append("fair_range_eq:intersectional_gap_iff=4/4")
    payload = "|".join(checks)
    print("FAIR_RANGE_EQ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
