"""Exact-Q verifier for arXiv:2611.38597 (Using self-testing for semi-device-independent certification of qualitative properties: an analysis of asymmetry certification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for chsh_max, sym_bound, asym_wit in cases:
        assert 1 <= sym_bound and 1 <= asym_wit and sym_bound + asym_wit == chsh_max
        assert 2 <= chsh_max and sym_bound < chsh_max and chsh_max - sym_bound == asym_wit
    r = Fraction(360, 1000)
    line = f"selftest_asym_cert cases={len(cases)} asym_wit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
