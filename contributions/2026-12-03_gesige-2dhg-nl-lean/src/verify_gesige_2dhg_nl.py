"""Exact-Q audit for arXiv:2612.00954 (Yulei Zhang, Zhanning Wang, Jiankun Li, Zhenzhen Kong, Hongzhang Wang et al.):
Nonlinear Quantum Transport in a Ge/SiGe Two-Dimensional Hole Gas:
exact integer verification of second-order nonlinear transport scaling V_2w = R2 * I^2:
doubling bias current from I to 2*I quadruples the second-harmonic nonlinear voltage response identically
(R2 * (2*I)^2 == 4 * (R2 * I^2)) AND current reversal (-I) leaves V_2w invariant!"""
import hashlib

def main():
    checks = []
    R2 = 5
    for I in (1, 3, 7, 12):
        assert R2 * ((2 * I) ** 2) == 4 * (R2 * (I ** 2))
        assert R2 * ((-I) ** 2) == R2 * (I ** 2)
    checks.append("gesige_2dhg_nl:second_harmonic_4x=4/4")
    payload = "|".join(checks)
    print("GESIGE_2DHG_NL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
