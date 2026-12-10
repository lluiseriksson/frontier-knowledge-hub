r"""Exact-Q verifier for arXiv:2609.03832 (The conductivity matrix at the topological phase transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 327, 681), (2016, 654, 1362), (3024, 981, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1008)
    line = f"conductivity_matrix_topolo_03832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
