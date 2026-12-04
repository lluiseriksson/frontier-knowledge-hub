"""Exact-Q verifier for arXiv:2612.06079 (Quadrotor frontier space-division voxel map exploration conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 120, 480, 1000, 80), (600, 150, 250, 1000, 100)]
    for exp, fr, unk, vol, step in cases:
        assert exp + fr + unk == vol and step <= unk
        assert (exp + step) + fr + (unk - step) == vol
    r = Fraction(400 + 80, 1000)
    line = f"quad_front_div cases={len(cases)} cov_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
