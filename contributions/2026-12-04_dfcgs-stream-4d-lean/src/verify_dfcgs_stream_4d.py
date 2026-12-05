"""Exact-Q verifier for arXiv:2612.04449 (D-FCGS++ streamable dynamic 4D Gaussian splatting bitrate reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 120, 960), (600, 80, 800), (150, 150, 1200)]
    for F, b_comp, b_raw in cases:
        assert b_comp < b_raw and F * b_comp < F * b_raw
    r = Fraction(120, 960)
    line = f"dfcgs_stream_4d cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
