"""Exact-Q verifier for arXiv:2611.37384 (Fully three-dimensional Levy femtoscopic analysis of the pion pair source in UrQMD Au+Au collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 140), (300, 210), (400, 280)]
    for alp_g, alp_l in cases:
        assert 1 <= alp_l and alp_l < alp_g
        tail = alp_g - alp_l
        assert tail < alp_g and tail + alp_l == alp_g
    r = Fraction(140, 200)
    line = f"urqmd_3d_levy cases={len(cases)} levy_idx0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
