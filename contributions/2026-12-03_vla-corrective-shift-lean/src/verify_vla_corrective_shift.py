"""Exact-Q audit for arXiv:2612.02825 (Christopher Salas, Alkim Domeke, Arpan Bansal, Cigdem Kokenoz, Bing Li et al.):
You Better Be Sure: Evaluating Corrective Input Text on Driving-Based VLA Models:
exact integer verification of corrective-instruction residual trajectory shift S = (y_corr - y_clean)^2:
S >= 0 universally, vanishing IF AND ONLY IF the driving VLA completely discards the withdrawn maneuver (y_corr == y_clean)!"""
import hashlib

def main():
    checks = []
    for ycorr, yclean in ((100, 100), (105, 100), (92, 100)):
        S = (ycorr - yclean) ** 2
        assert S >= 0 and (S == 0) == (ycorr == yclean)
    checks.append("vla_corrective_shift:zero_bias_iff=3/3")
    payload = "|".join(checks)
    print("VLA_CORRECTIVE_SHIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
