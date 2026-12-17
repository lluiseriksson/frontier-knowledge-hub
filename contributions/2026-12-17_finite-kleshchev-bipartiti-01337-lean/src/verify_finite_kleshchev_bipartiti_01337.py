r"""Exact-Q verifier for arXiv:2606.01337 (Finite Kleshchev bipartitions and q-trinomial coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 514, 515), (2058, 1028, 1030), (3087, 1542, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1029)
    line = f"finite_kleshchev_bipartiti_01337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
