"""Exact-Q audit for arXiv:2612.02907 (Aman Desai, Keisho Hidaka):
Hunting for quark flavour violating decay H(125) -> b s at the FCC-ee:
exact integer verification of FCC-ee Higgs-strahlung (e+e- -> Z H) kinematic production threshold:
at center-of-mass energy sqrt(s) = 240 GeV, with m_H = 125 GeV and m_Z = 91 GeV,
threshold m_H + m_Z == 216 GeV lies strictly below 240 GeV with exact kinetic surplus 24 GeV > 0!"""
import hashlib

def main():
    checks = []
    s, mH, mZ = 240, 125, 91
    assert mH + mZ == 216 < s
    assert s - (mH + mZ) == 24 > 0
    checks.append("fccee_zh_240:kinematic_surplus_24gev=2/2")
    payload = "|".join(checks)
    print("FCCEE_ZH_240:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
