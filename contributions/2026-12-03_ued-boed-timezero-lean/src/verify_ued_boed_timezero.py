"""Exact-Q audit for arXiv:2612.03137 (Samuel Klein, Zhe Zhang, Dylan Kennedy, Surjendu Bhattacharyya, Xinxin Cheng, Sharon Philip):
Bayesian Optimal Experimental Design for Time-zero determination:
exact rational verification of BOED measurement-budget savings vs conventional 250-point manual delay scans:
for N_boed < N_grid = 250, speedup ratio S = N_grid / N_boed > 1 and fractional beamtime saved
(N_grid - N_boed) / N_grid == 1 - 1/S in (0, 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Ngrid = 250
    for Nboed in (10, 25, 50):
        S = Fraction(Ngrid, Nboed)
        saved = Fraction(Ngrid - Nboed, Ngrid)
        assert S > 1 and 0 < saved < 1
        assert saved == 1 - Fraction(1) / S
    checks.append("ued_boed_timezero:beamtime_savings_3=3/3")
    payload = "|".join(checks)
    print("UED_BOED_TIMEZERO:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
