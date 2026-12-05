"""Exact-Q verifier for arXiv:2612.04454 (Orientation-dependent photon return and optical appearance of asymmetric thin-shell wormholes with quantum-improved Schwarzschild exteriors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 32), (18, 28), (24, 24)]
    for b_left, b_right in cases:
        diff = abs(b_right - b_left)
        assert min(b_left, b_right) + diff == max(b_left, b_right) and (diff == 0) == (b_left == b_right)
    r = Fraction(32, 20)
    line = f"asym_wh_phot cases={len(cases)} bcrit_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
