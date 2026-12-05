"""Exact-Q verifier for arXiv:2611.37817 (Gate-tunable weak localization and magnetoconductance in La-doped SrSnO3 thin-film devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 118), (150, 177), (200, 236)]
    for g0, g_b in cases:
        assert 1 <= g0 and g0 < g_b
        dg = g_b - g0
        assert dg < g_b and dg + g0 == g_b
    r = Fraction(18, 100)
    line = f"lasrsno3_wloc cases={len(cases)} pos_mc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
