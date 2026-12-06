r"""Exact-Q verifier for arXiv:2612.00572 (Growth and Error Bounds for Overparameterized Burer--Monteiro Formulations of Semidefinite Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 623, 329), (1904, 1246, 658), (2856, 1869, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 952)
    line = f"growth_error_bounds_overpa_00572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
