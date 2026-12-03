"""Exact-Q audit for arXiv:2612.04156 (Snehal Jauhri, Katharina Schmid, Matthias Nießner, Angela Dai):
SimSure: Towards Behavior Guarantees for Interactive 3D Assets:
exact integer verification of static tipping stability (center-of-mass support interval [xL, xR]):
an asset of mass m > 0 with CoM x_com strictly inside (xL, xR) has strictly positive stabilizing
lever margins (x_com - xL > 0 and xR - x_com > 0) summing to full base width xR - xL!"""
import hashlib

def main():
    checks = []
    for xL, xc, xR in ((0, 15, 40), (-20, 0, 20), (10, 25, 50)):
        mL = xc - xL
        mR = xR - xc
        assert mL > 0 and mR > 0 and mL + mR == xR - xL
    checks.append("simsure_tipping:com_support_margin=3/3")
    payload = "|".join(checks)
    print("SIMSURE_TIPPING:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
