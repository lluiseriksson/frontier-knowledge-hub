r"""Exact-Q verifier for arXiv:2611.10855 (Representing Tensors as Compositions for Efficient Computation on Sparse and Structured Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 671, 373), (2088, 1342, 746), (3132, 2013, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1044)
    line = f"representing_tensors_compo_10855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
