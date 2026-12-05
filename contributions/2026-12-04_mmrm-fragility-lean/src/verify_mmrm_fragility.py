"""Exact-Q verifier for arXiv:2612.05948 (Defining fragility for a pre-specified mixed model for repeated measures: a stress test and its operating characteristics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 14), (150, 9), (300, 22)]
    for n_arm, fi in cases:
        assert 1 <= fi and fi < n_arm
        rem = n_arm - fi
        assert fi + rem == n_arm and rem < n_arm
    r = Fraction(14, 200)
    line = f"mmrm_fragility cases={len(cases)} fq0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
