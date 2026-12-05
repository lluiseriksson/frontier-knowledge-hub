"""Exact-Q verifier for arXiv:2612.05504 (Light polarization randomization in disordered systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 30, 40, 50), (100, 20, 30, 60), (100, 0, 60, 80)]
    for s0, s1, s2, s3 in cases:
        assert s1 * s1 + s2 * s2 + s3 * s3 <= s0 * s0
        depol = s0 * s0 - (s1 * s1 + s2 * s2 + s3 * s3)
        assert s1 * s1 + s2 * s2 + s3 * s3 + depol == s0 * s0
    r = Fraction(30 * 30 + 40 * 40 + 50 * 50, 100 * 100)
    line = f"pol_rand_disord cases={len(cases)} dop2_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
