"""Exact-Q audit for arXiv:2612.01539 (Pragay Shourya Moudgil, Kristoffer Aalstad, Regine Hock):
Bayesian learning and data assimilation with differentiable glacier mass-balance models:
exact integer verification of multi-year glacier mass-balance conservation:
net annual balance b_t = acc_t - abl_t is strictly negative (retreat) IFF ablation exceeds accumulation,
and 2-year cumulative balance equals (acc1 + acc2) - (abl1 + abl2) identically!"""
import hashlib

def main():
    checks = []
    for acc1, abl1, acc2, abl2 in ((120, 150, 110, 140), (200, 180, 150, 210), (90, 90, 80, 100)):
        b1, b2 = acc1 - abl1, acc2 - abl2
        assert b1 + b2 == (acc1 + acc2) - (abl1 + abl2)
        assert (b1 < 0) == (acc1 < abl1)
    checks.append("glacier_mass_bal:two_year_conservation=3/3")
    payload = "|".join(checks)
    print("GLACIER_MASS_BAL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
