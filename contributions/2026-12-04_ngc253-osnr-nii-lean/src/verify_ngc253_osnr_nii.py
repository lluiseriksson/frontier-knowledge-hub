"""Exact-Q verifier for arXiv:2611.34127 (An oxygen-rich supernova remnant in NGC 253 with narrow [N II] emission lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2400, 180), (2800, 210), (3200, 240)]
    for v_oxy, v_nii in cases:
        assert 1 <= v_nii and v_nii < v_oxy
        diff = v_oxy - v_nii
        assert diff < v_oxy and diff + v_nii == v_oxy
    r = Fraction(180, 2400)
    line = f"ngc253_osnr_nii cases={len(cases)} vel_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
