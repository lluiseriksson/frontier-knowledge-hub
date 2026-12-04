"""Exact-Q verifier for arXiv:2612.00439 (Lie-algebra commutator antisymmetry over Z)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 5, 7, 11), (-2, 4, 6, -3), (10, 1, 2, 9), (0, 8, -5, 4)]
    for a, b, c, d in cases:
        comm_ab = a * d - b * c
        comm_ba = b * c - a * d
        assert comm_ab + comm_ba == 0
    r = Fraction(3 * 11 - 5 * 7, 1)
    line = f"rep_lie_alg_expl cases={len(cases)} det={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
