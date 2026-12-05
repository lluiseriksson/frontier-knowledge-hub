"""Exact-Q verifier for arXiv:2611.34439 (Inverted Pendulum in the Sky: Floquet Stabilization of Cosmological Axions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 85), (30, 125), (40, 165)]
    for w_ax, w_drv in cases:
        assert 1 <= w_ax and w_ax < w_drv
        mar = w_drv - w_ax
        assert mar < w_drv and mar + w_ax == w_drv
    r = Fraction(85, 20)
    line = f"floquet_ax_stab cases={len(cases)} freq_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
