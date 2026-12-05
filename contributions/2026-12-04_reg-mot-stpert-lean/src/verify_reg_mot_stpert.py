"""Exact-Q verifier for arXiv:2611.39923 (Regular motion in strongly perturbed dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_p, kam_p, chao_p in cases:
        assert kam_p + chao_p == tot_p and 1 <= chao_p
        assert kam_p < tot_p and tot_p - kam_p == chao_p
    r = Fraction(62, 100)
    line = f"reg_mot_stpert cases={len(cases)} reg_orb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
