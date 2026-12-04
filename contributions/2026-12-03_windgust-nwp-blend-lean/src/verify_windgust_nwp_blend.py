"""Exact-Q verifier for arXiv:2612.02711 (Surface observations + NWP wind gust blending)."""
import hashlib
from fractions import Fraction

def main():
    v_obs, v_nwp = Fraction(5, 2), Fraction(7, 2)
    v_blend = (v_obs * v_nwp) / (v_obs + v_nwp)
    assert v_blend < min(v_obs, v_nwp)
    # Check arbitrary convex weight w gives MSE >= v_blend
    for num in range(0, 11):
        w = Fraction(num, 10)
        mse = w * w * v_obs + (1 - w) * (1 - w) * v_nwp
        assert mse >= v_blend
    line = f"v_obs={v_obs} v_nwp={v_nwp} v_blend={v_blend}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
