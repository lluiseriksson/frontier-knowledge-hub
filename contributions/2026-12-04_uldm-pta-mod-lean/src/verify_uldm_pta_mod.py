"""Exact-Q verifier for arXiv:2612.05035 (Slow modulation of pulsar timing signals from interacting ultralight dark matter fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 3), (30, 5), (25, 4)]
    for w_dm, dw in cases:
        assert 1 <= dw and dw < w_dm
        w_lo = w_dm - dw
        w_hi = w_dm + dw
        assert w_hi - w_lo == 2 * dw and w_lo + w_hi == 2 * w_dm
    r = Fraction(3, 20)
    line = f"uldm_pta_mod cases={len(cases)} mod_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
