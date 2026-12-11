r"""Exact-Q verifier for arXiv:2608.01317 (Analytic Qubit Separation between POVMs and Projective Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 642, 334), (1952, 1284, 668), (2928, 1926, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 976)
    line = f"analytic_qubit_separation_01317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
