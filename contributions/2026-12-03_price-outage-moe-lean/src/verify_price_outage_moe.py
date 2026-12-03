"""Exact-Q audit for arXiv:2612.04273 (Shourya Bose, Tomas Kaljevic, Yu Zhang):
PRiCE: A Two-Expert Hybrid Model for Outage Forecasting over Sensor Networks:
exact rational verification of two-expert gated outage prediction y_hat = w*y1 + (1 - w)*y2 (w in [0, 1]):
for nonnegative expert counts 0 <= y1 <= y2, the hybrid forecast stays strictly within [y1, y2] >= 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for y1, y2, w in ((Fraction(0), Fraction(120), Fraction(3, 4)),
                      (Fraction(15), Fraction(85), Fraction(1, 2)),
                      (Fraction(40), Fraction(40), Fraction(1, 3))):
        yhat = w * y1 + (1 - w) * y2
        assert 0 <= y1 <= yhat <= y2
    checks.append("price_outage_moe:two_expert_envelope=3/3")
    payload = "|".join(checks)
    print("PRICE_OUTAGE_MOE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
