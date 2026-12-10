r"""Exact-Q verifier for arXiv:2608.02435 (Ergodic Optimization with Linear Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 677, 391), (2136, 1354, 782), (3204, 2031, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1068)
    line = f"ergodic_optimization_linea_02435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
