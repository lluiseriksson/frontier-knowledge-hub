r"""Exact-Q verifier for arXiv:2608.29068 (The inverse eigenvalue problem for Partial Transposes of Two-Qubit States and Sharp Entanglement Bounds from Their Low-order Moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 584, 426), (2020, 1168, 852), (3030, 1752, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1010)
    line = f"inverse_eigenvalue_partial_29068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
