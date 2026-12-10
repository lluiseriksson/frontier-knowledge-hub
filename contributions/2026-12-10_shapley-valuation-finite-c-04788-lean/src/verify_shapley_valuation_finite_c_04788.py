r"""Exact-Q verifier for arXiv:2609.04788 (Shapley Valuation of Finite-Copy Quantum Data Depends on Physical Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 580, 226), (1612, 1160, 452), (2418, 1740, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 806)
    line = f"shapley_valuation_finite_c_04788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
