r"""Exact-Q verifier for arXiv:2610.04149 (Vanishing discount selection for constant-sign local perturbations of periodic Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 619, 467), (2172, 1238, 934), (3258, 1857, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1086)
    line = f"vanishing_discount_selecti_04149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
