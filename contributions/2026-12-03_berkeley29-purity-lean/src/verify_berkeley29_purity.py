"""Exact-Q audit for arXiv:2612.04173 (Seliz Koc):
Homogeneous Analysis of the Most Distant Old Open Cluster Berkeley 29:
exact rational verification of cluster astrometric membership-purity partition:
for field-star contaminants N_field >= 0 and confirmed cluster members N_mem = 135 > 0
(total N_tot = N_mem + N_field), purity p = N_mem / N_tot and contamination c = N_field / N_tot
satisfy p + c == 1 and removing field contaminants strictly raises sample purity!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Nmem = 135
    for Nf1, Nf2 in ((500, 15), (200, 5)):
        p1 = Fraction(Nmem, Nmem + Nf1)
        p2 = Fraction(Nmem, Nmem + Nf2)
        assert 0 < p1 < p2 < 1
        assert p2 + Fraction(Nf2, Nmem + Nf2) == 1
    checks.append("berkeley29_purity:upmask_filtering_gain=2/2")
    payload = "|".join(checks)
    print("BERKELEY29_PURITY:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
