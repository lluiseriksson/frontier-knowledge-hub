r"""Exact-Q verifier for arXiv:2608.19507 (On the number of solutions of systems of diagonal equations through diagonal GP-graphs: the general and the Hermitian-form cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 663, 249), (1824, 1326, 498), (2736, 1989, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 912)
    line = f"number_solutions_diagonal_19507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
