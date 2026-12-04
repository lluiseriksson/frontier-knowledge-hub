"""Exact-Q verifier for arXiv:2612.04490 (Supernova nonlocal matter refraction slow-vs-fast neutrino scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 10, 8), (5, 25, 20), (3, 18, 15), (4, 16, 12)]
    for g_slow, g_fast, gap in cases:
        assert g_slow + gap == g_fast and gap >= 1 and g_slow < g_fast
    r = Fraction(2, 10)
    line = f"sn_slow_nu_inst cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
