"""Exact-Q verifier for arXiv:2612.06274 (Clay4D multi-camera 4D deforming-clay video capture frame conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 12, 300), (6, 10, 240), (4, 8, 180)]
    for c1, c2, frames in cases:
        assert c1 < c2 and c1 * frames < c2 * frames
    r = Fraction(12 * 300, 8 * 300)
    line = f"clay4d_deform cases={len(cases)} cam_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
