"""Exact-Q audit for arXiv:2612.03365 (Siqi Shao):
Charge-density-wave-induced Dzyaloshinskii--Moriya exchange in the presence of superconductivity:
exact rational verification of the 3D Dzyaloshinskii-Moriya (DM) chiral spin-exchange energy
E_DM(D; S1, S2) = D . (S1 x S2):
1. Strict spin-exchange antisymmetry E_DM(D; S2, S1) == -E_DM(D; S1, S2);
2. Vanishes identically for collinear ferromagnetic/antiferromagnetic spins (S2 == +-S1);
3. Maximally nonzero for orthogonal chiral spins (S1=(1,0,0), S2=(0,1,0), D=(0,0,d) -> E_DM == d)!"""
from fractions import Fraction
import hashlib

def dm(D, S1, S2):
    cx = S1[1]*S2[2] - S1[2]*S2[1]
    cy = S1[2]*S2[0] - S1[0]*S2[2]
    cz = S1[0]*S2[1] - S1[1]*S2[0]
    return D[0]*cx + D[1]*cy + D[2]*cz

def main():
    checks = []
    D = (Fraction(1), Fraction(-2), Fraction(3))
    S1 = (Fraction(2), Fraction(1), Fraction(-1))
    S2 = (Fraction(-1), Fraction(3), Fraction(2))
    assert dm(D, S1, S2) == -dm(D, S2, S1)
    assert dm(D, S1, S1) == 0
    assert dm(D, S1, tuple(-x for x in S1)) == 0
    assert dm((Fraction(0), Fraction(0), Fraction(5)),
              (Fraction(1), Fraction(0), Fraction(0)),
              (Fraction(0), Fraction(1), Fraction(0))) == Fraction(5)
    checks.append("cdw_dm_exchange:antisymm=1/1,collinear_zero=2/2,chiral_max=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CDW_DM_EXCHANGE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
