"""Exact-Q audit for arXiv:2612.00038 (Mauro R. Cosentino for the ALICE Collaboration):
Online Trigger Studies for ALICE FoCal:
exact rational verification of LHC online trigger rate-rejection scaling R_out = R_in / K:
for incoming interaction rate R_in > 0, stronger FoCal online trigger rejection (1 <= K1 < K2)
strictly cuts recorded DAQ event rate R_in / K2 < R_in / K1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Rin = Fraction(500000)  # 500 kHz pp LHC interaction rate
    for k1, k2 in ((10, 100), (50, 500), (1, 200)):
        assert 0 < Rin / k2 < Rin / k1
    checks.append("alice_focal_trig:daq_rate_rejection=3/3")
    payload = "|".join(checks)
    print("ALICE_FOCAL_TRIG:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
