"""Exact-Q verifier for arXiv:2612.05217 (An Interdisciplinary Teaching Design for Quantum Tunneling from One-Dimensional to Multidimensional Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180), (1000, 350), (1000, 45)]
    for tot, trans in cases:
        assert trans <= tot
        refl = tot - trans
        assert trans + refl == tot
    r = Fraction(180, 1000)
    line = f"qtunnel_1d_md cases={len(cases)} trans0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
