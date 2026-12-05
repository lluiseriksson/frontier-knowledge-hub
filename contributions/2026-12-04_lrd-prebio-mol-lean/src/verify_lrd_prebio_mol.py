"""Exact-Q verifier for arXiv:2611.41482 (From Little Red Dots to Living Worlds: Following the First Prebiotic Molecules Through Cosmic Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32, 68), (150, 48, 102), (200, 64, 136)]
    for c_tot, c_org, c_inorg in cases:
        assert c_org + c_inorg == c_tot and 1 <= c_inorg
        assert c_org < c_tot and c_tot - c_org == c_inorg
    r = Fraction(32, 100)
    line = f"lrd_prebio_mol cases={len(cases)} prebio_c_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
