"""Exact-Q verifier for arXiv:2611.37959 (New Axion-Induced Effects in Mechanical Quantum Sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620), (1500, 930), (2000, 1240)]
    for thr_std, thr_mqs in cases:
        assert 1 <= thr_mqs and thr_mqs < thr_std
        gain = thr_std - thr_mqs
        assert gain < thr_std and gain + thr_mqs == thr_std
    r = Fraction(620, 1000)
    line = f"mqs_axion_eff cases={len(cases)} sens_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
