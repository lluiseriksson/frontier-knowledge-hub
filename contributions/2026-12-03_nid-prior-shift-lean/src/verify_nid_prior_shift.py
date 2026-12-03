"""Exact-Q audit for arXiv:2612.00810 (Huiheng Li, Zikang Liu):
Prior Shift in Disguise: Rethinking the Evaluation of Data Augmentation for Rare-Attack Network Intrusion Detection:
exact integer verification of rare-attack class-prior shift:
augmenting rare-attack flows by extra synthetic count s > 0 strictly raises attack share
(a + s) / (N + s) > a / N whenever benign flows exist (0 < a < N)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for a, N, s in ((10, 1000, 90), (5, 500, 100), (20, 200, 80)):
        assert Fraction(a, N) < Fraction(a + s, N + s) < 1
    checks.append("nid_prior_shift:synthetic_prior_inflation=3/3")
    payload = "|".join(checks)
    print("NID_PRIOR_SHIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
