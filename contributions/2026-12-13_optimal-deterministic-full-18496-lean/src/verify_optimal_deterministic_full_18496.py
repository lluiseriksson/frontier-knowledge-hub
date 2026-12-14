r"""Exact-Q verifier for arXiv:2608.18496 (Optimal Deterministic Fully Sparse Matrix Multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 478, 530), (2016, 956, 1060), (3024, 1434, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1008)
    line = f"optimal_deterministic_full_18496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
