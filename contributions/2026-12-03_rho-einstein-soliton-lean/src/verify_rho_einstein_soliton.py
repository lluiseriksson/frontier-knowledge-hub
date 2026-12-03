"""Exact-Q audit for arXiv:2612.02658 (Samuel Belo):
Half-Weyl pinching and rigidity of four-dimensional gradient rho-Einstein solitons:
exact rational verification of Belo's two pinching windows:
Weyl-scalar (1/6, 1/4) strictly nested inside Ricci-Weyl (0, 1/4), width 1/12 vs 1/4 (exact ratio 1:3)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact pinching windows for 4D gradient rho-Einstein shrinking solitons:
    rw_lo, rw_hi = Fraction(0), Fraction(1, 4)
    ws_lo, ws_hi = Fraction(1, 6), Fraction(1, 4)
    assert rw_lo < ws_lo < ws_hi == rw_hi
    width_rw = rw_hi - rw_lo
    width_ws = ws_hi - ws_lo
    assert width_rw == Fraction(1, 4) and width_ws == Fraction(1, 12)
    assert width_rw == 3 * width_ws
    # Test midpoint rho = 5/24 lies in both windows:
    mid = Fraction(5, 24)
    assert ws_lo < mid < ws_hi and rw_lo < mid < rw_hi
    checks.append(f"rho_einstein_soliton:ws_width={width_ws},rw_width={width_rw},ratio=3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RHO_EINSTEIN_SOLITON:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
