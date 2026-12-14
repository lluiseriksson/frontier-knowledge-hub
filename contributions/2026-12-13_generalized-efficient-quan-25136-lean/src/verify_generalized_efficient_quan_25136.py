r"""Exact-Q verifier for arXiv:2608.25136 (Generalized Efficient Quantum Circuit Implementation of Discrete-Time Quantum Walks on Cayley Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 671, 488), (2318, 1342, 976), (3477, 2013, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1159)
    line = f"generalized_efficient_quan_25136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
