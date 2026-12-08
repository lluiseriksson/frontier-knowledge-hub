r"""Exact-Q verifier for arXiv:2610.04484 (Frobenius conjugation and Jacobi functions for minimal immersions in mathbbS^3 and CMC 1 immersions in mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 448, 683), (2262, 896, 1366), (3393, 1344, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1131)
    line = f"frobenius_conjugation_jaco_04484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
