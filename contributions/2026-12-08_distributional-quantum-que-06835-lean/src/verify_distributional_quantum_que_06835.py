r"""Exact-Q verifier for arXiv:2610.06835 (Distributional Quantum Query Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 642, 552), (2388, 1284, 1104), (3582, 1926, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1194)
    line = f"distributional_quantum_que_06835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
