"""Exact-Q audit for arXiv:2612.03013 (Austin D. Fraley, Laura Blecha, Aimee L. Schechter, Xuejian Shen, Julia M. Comerford):
A CNN-based Morphological Examination of Two Galaxy Mergers & their Observability Timescales in the High-Temporal-Resolution TNG50 Subboxes:
exact rational verification of empirical cosmic galaxy-merger rate R = f_pair / T_obs:
for fixed observed disturbed-pair fraction f_pair > 0, longer morphological observability timescale
(0 < T1 < T2) strictly lowers the inferred galaxy-merger rate f_pair / T2 < f_pair / T1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    fp = Fraction(5, 100)  # 5% disturbed fraction
    for T1, T2 in ((Fraction(1, 2), Fraction(2)), (Fraction(1), Fraction(3)), (Fraction(2, 5), Fraction(1))):
        assert 0 < fp / T2 < fp / T1
    checks.append("tng50_merger_t:inverse_timescale_rate=3/3")
    payload = "|".join(checks)
    print("TNG50_MERGER_T:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
