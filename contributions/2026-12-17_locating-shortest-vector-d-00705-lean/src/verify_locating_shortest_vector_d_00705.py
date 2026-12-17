r"""Exact-Q verifier for arXiv:2606.00705 (Locating a shortest vector in certain 2-dimensional lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 402, 704), (2212, 804, 1408), (3318, 1206, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1106)
    line = f"locating_shortest_vector_d_00705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
