"""Exact-Q audit for arXiv:2612.03551 (M. Amin Yazdi):
A privacy-assessed synthetic cohort of longitudinal laboratory and diabetes-clinic histories: generation, fidelity, usefulness and limits:
exact integer & rational verification of Edition-1 synthetic clinical cohort (194,745 total, 12,456 diabetes-clinic):
non-diabetes-clinic lab-only records equal exact 182,289 (12456 + 182289 == 194745), and diabetes
records represent strictly between 6% and 7% of the cohort (6/100 < 12456/194745 < 7/100)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    assert 12456 + 182289 == 194745
    frac = Fraction(12456, 194745)
    assert Fraction(6, 100) < frac < Fraction(7, 100)
    checks.append("synth_clin_194k:cohort_6p4pct_exact=2/2")
    payload = "|".join(checks)
    print("SYNTH_CLIN_194K:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
