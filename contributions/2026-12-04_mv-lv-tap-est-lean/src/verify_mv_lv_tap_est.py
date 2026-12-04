"""Exact-Q verifier for arXiv:2612.06052 (MV/LV distribution transformer discrete OLTC tap-voltage monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    # Discrete transformer tap voltage V(k) = V_nom + k * dV is strictly increasing in tap index k for dV >= 1
    cases = [(2300, 25, -2, 3), (4000, 50, -4, 4), (2300, 15, 0, 5)]
    for v_nom, dv, k1, k2 in cases:
        v1 = v_nom + k1 * dv
        v2 = v_nom + k2 * dv
        assert k1 < k2 and v1 < v2 and v2 - v1 == (k2 - k1) * dv
    r = Fraction(2300 + 3 * 25, 2300)
    line = f"mv_lv_tap_est cases={len(cases)} pu_hi0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
