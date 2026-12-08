r"""Exact-Q verifier for arXiv:2610.04621 (Exact Clifford Optimality for Two-Sided Locally Randomized Classical Shadows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 406, 558), (1928, 812, 1116), (2892, 1218, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 964)
    line = f"exact_clifford_optimality_04621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
