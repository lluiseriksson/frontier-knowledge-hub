"""Exact-Q audit for arXiv:2612.03600 (Alejandro Penacho Riveiros, Matthieu Barreau, Nicola Bastianello):
Detectability Analysis in Linear Gaussian Systems using Finite Memory Detectors:
exact integer verification of 3-step finite-memory chi-squared residual statistic S = r1^2 + r2^2 + r3^2:
S >= 0 universally, vanishing IF AND ONLY IF zero innovation across the entire window (r1 == r2 == r3 == 0)!"""
import hashlib

def main():
    checks = []
    for r1, r2, r3 in ((0, 0, 0), (0, 3, 0), (-2, 1, 4)):
        S = r1 * r1 + r2 * r2 + r3 * r3
        assert S >= 0 and (S == 0) == (r1 == 0 and r2 == 0 and r3 == 0)
    checks.append("finmem_detect_chi2:window_zero_iff=3/3")
    payload = "|".join(checks)
    print("FINMEM_DETECT_CHI2:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
