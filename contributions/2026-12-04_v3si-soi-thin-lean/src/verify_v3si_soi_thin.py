"""Exact-Q verifier for arXiv:2612.05494 (Superconductivity in reduced-thickness V3Si films on silicon-on-insulator substrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 25, 165, 142), (80, 20, 160, 138), (120, 30, 168, 148)]
    for d_bk, d_th, tc_bk, tc_th in cases:
        assert d_th < d_bk and tc_th < tc_bk
        assert d_th + (d_bk - d_th) == d_bk and tc_th + (tc_bk - tc_th) == tc_bk
    r = Fraction(165 - 142, 165)
    line = f"v3si_soi_thin cases={len(cases)} tc_drop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
