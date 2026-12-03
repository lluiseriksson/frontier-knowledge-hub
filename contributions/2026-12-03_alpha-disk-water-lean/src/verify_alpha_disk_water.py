"""Exact-Q audit for arXiv:2612.02665 (Jea Adams Redai, Jenny Calahan, Karin I. Oberg, Sean M. Andrews, Alice Booth, William Balmer):
Metal-Poor but Water-Rich: The Protoplanetary Disks of alpha-Enhanced Stars:
exact rational verification of disk C/O stoichiometry water-ice reservoir:
when CO formation locks up min(C, O) atoms of both carbon and oxygen, free oxygen available for H2O
formation is O_free = max(0, O - C), which is STRICTLY POSITIVE IFF C / O < 1 (alpha-enhancement boosts O/Fe!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for C, O in ((Fraction(4), Fraction(10)), (Fraction(5), Fraction(9)), (Fraction(8), Fraction(8)), (Fraction(10), Fraction(6))):
        O_free = max(Fraction(0), O - C)
        assert (O_free > 0) == (C / O < 1)
    checks.append("alpha_disk_water:co_stoichiometry_iff=4/4")
    payload = "|".join(checks)
    print("ALPHA_DISK_WATER:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
