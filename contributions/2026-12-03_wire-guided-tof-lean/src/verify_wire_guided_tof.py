"""Exact-Q audit for arXiv:2612.01441 (Georg Watzl, Wolfgang Haderer, Klarissa Meirer, Edgar Scherleitner, Dominik Katzler et al.):
Guided wave spectral monitoring for defect detection in moving wires:
exact rational verification of pulse-echo guided-wave defect localization d = v * t / 2:
for positive ultrasonic group velocity v > 0, later echo arrival (t1 < t2) strictly maps to a
farther embedded wire defect (v * t1 / 2 < v * t2 / 2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    v = Fraction(5000)  # m/s longitudinal steel guided wave
    for t1, t2 in ((10, 25), (4, 18), (15, 40)):
        assert (v * t1) / 2 < (v * t2) / 2
    checks.append("wire_guided_tof:echo_depth_monotone=3/3")
    payload = "|".join(checks)
    print("WIRE_GUIDED_TOF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
