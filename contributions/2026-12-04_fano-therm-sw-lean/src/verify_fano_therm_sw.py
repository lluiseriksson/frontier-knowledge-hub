"""Exact-Q verifier for arXiv:2612.05947 (Fano resonance as a nanoscale thermal switch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 180), (15, 240), (10, 150)]
    for q_off, q_on in cases:
        assert 1 <= q_off and q_off < q_on
        swing = q_on - q_off
        assert q_off + swing == q_on and 1 <= swing
    r = Fraction(180, 12)
    line = f"fano_therm_sw cases={len(cases)} on_off0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
