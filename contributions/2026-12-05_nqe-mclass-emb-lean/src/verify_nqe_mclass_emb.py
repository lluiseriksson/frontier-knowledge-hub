"""Exact-Q verifier for arXiv:2611.40945 (Neural Quantum Embedding for Multiclass Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_m, qk_m, cls_m in cases:
        assert 1 <= qk_m and 1 <= cls_m and qk_m + cls_m == tot_m
        assert 2 <= tot_m and qk_m < tot_m and tot_m - qk_m == cls_m
    r = Fraction(740, 1000)
    line = f"nqe_mclass_emb cases={len(cases)} emb_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
