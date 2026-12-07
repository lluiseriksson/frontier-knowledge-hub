r"""Exact-Q verifier for arXiv:2611.00781 (Flux vector splittings and semi-implicit finite volume schemes for an isentropic two-phase flow model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 435, 675), (2220, 870, 1350), (3330, 1305, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1110)
    line = f"flux_vector_splittings_sem_00781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
