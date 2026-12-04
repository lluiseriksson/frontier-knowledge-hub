"""Exact-Q verifier for arXiv:2612.03154 (QuakeMind seismic P-S wave arrival-time distance law)."""
import hashlib
from fractions import Fraction

def main():
    vp, vs = Fraction(6, 1), Fraction(7, 2)  # 6.0 km/s P-wave, 3.5 km/s S-wave
    d1, d2 = Fraction(42, 1), Fraction(84, 1)  # km
    dt1 = d1 / vs - d1 / vp
    dt2 = d2 / vs - d2 / vp
    assert Fraction(0, 1) < dt1 < dt2
    assert dt1 == d1 * (vp - vs) / (vp * vs)
    line = f"vp={vp} vs={vs} dt(42km)={dt1}s dt(84km)={dt2}s"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
