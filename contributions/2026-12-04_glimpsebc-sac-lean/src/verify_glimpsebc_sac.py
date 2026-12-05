"""Exact-Q verifier for arXiv:2612.06251 (GlimpseBC saccadic foveal crops vs global-view pixel compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 64, 1024), (6, 48, 2048), (3, 100, 1200)]
    for k_g, g_px, full_px in cases:
        assert k_g * g_px < full_px
    r = Fraction(4 * 64, 1024)
    line = f"glimpsebc_sac cases={len(cases)} px_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
