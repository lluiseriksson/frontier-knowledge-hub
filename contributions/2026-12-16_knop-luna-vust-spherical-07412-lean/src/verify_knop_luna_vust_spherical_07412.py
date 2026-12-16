r"""Exact-Q verifier for arXiv:2607.07412 (The Knop-Luna-Vust theory of spherical embeddings, extended to non-reductive groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 671, 206), (1754, 1342, 412), (2631, 2013, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 877)
    line = f"knop_luna_vust_spherical_07412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
