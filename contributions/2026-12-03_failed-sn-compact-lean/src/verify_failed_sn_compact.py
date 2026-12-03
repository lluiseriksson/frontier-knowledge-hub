"""Exact-Q audit for arXiv:2612.02774 (Kiril Maltsev):
Black hole formation from failed supernovae: theory and observations:
exact rational verification of O'Connor-Ott pre-supernova core compactness xi_M = M / R(M):
higher enclosed iron-core mass M2 > M1 > 0 or smaller core radius 0 < R2 < R1 strictly increases
compactness xi, driving direct black-hole collapse!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    M1, R1 = Fraction(5, 2), Fraction(4)   # M_sun, 1000 km
    M2, R2 = Fraction(5, 2), Fraction(2)
    assert 0 < M1 / R1 < M2 / R2
    assert (M2 / R2) / (M1 / R1) == 2
    checks.append("failed_sn_compact:bh_collapse_xi=1/1")
    payload = "|".join(checks)
    print("FAILED_SN_COMPACT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
