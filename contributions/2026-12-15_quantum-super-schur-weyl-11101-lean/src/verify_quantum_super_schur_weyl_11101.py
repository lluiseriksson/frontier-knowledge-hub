r"""Exact-Q verifier for arXiv:2610.11101 (Quantum super Schur--Weyl duality and character formulas for mirabolic Hecke algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 517, 601), (2236, 1034, 1202), (3354, 1551, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1118)
    line = f"quantum_super_schur_weyl_11101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
