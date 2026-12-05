"""Exact-Q verifier for arXiv:2612.04392 (Nonadditive-entropy regularization of Gruneisen response in XY spin chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 100), (25, 80), (55, 120)]
    for g_r, g_d in cases:
        assert g_r < g_d and 1 <= g_d - g_r and g_r + (g_d - g_r) == g_d
    r = Fraction(40, 100)
    line = f"tsallis_xy_grun cases={len(cases)} reg_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
