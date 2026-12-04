"""Exact-Q verifier for arXiv:2612.04146 (GazeAhead driving anticipation braking headroom)."""
import hashlib
from fractions import Fraction

def main():
    v = Fraction(25, 1)       # 25 m/s (~90 km/h)
    t_ant = Fraction(4, 5)    # 0.8 s gaze anticipation lead time
    headroom = v * t_ant
    assert headroom == Fraction(20, 1) > 0
    line = f"speed_ms={v} lead_s={t_ant} braking_headroom_m={headroom}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
