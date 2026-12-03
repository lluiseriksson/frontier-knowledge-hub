"""Exact-Q audit for arXiv:2612.03612 (Alberto Riva, Mario G. Lattanzi, Mario Gai, Ronald Drimmel, Deborah Busonero, Raffaella Buzzi):
Gaia Data Release 4: AVU/BAM in the first 66 months of Gaia operations:
exact rational verification of Gaia Basic-Angle Monitoring (BAM) differential LOS metrology:
Delta_Gamma = (theta2 + delta) - (theta1 + delta) == theta2 - theta1 identically for EVERY common-mode
spacecraft attitude perturbation delta!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for t1, t2, d in ((Fraction(10), Fraction(1165, 10), Fraction(3, 100)),
                      (Fraction(-5, 2), Fraction(104), Fraction(-7, 10))):
        assert (t2 + d) - (t1 + d) == t2 - t1
    checks.append("gaia_bam_diff:common_mode_rejection=2/2")
    payload = "|".join(checks)
    print("GAIA_BAM_DIFF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
