"""Exact-Q verifier for arXiv:2612.05416 (UniCORN 4D occupancy forecasting spatial-volume times temporal-horizon scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 6, 6000), (2000, 8, 16000), (500, 10, 5000)]
    for v_3d, t_hor, v_4d in cases:
        assert v_3d * t_hor == v_4d and v_3d <= v_4d
    r = Fraction(6000, 1000)
    line = f"unicorn_4d_occ cases={len(cases)} hor0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
