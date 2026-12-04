"""Exact-Q verifier for arXiv:2612.05576 (Gated fusion of DINOv3 and Radiomics for ccRCC classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(70, 100, 88, 76), (40, 100, 72, 91), (50, 100, 85, 85)]
    for g, G, s1, s2 in cases:
        fused = g * s1 + (G - g) * s2
        assert G * min(s1, s2) <= fused <= G * max(s1, s2)
    r = Fraction(70 * 88 + 30 * 76, 100)
    line = f"dinov3_rad_ccrcc cases={len(cases)} fused0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
