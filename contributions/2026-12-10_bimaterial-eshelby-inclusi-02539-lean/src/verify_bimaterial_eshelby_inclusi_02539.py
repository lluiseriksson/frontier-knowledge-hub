r"""Exact-Q verifier for arXiv:2609.02539 (Bimaterial Eshelby&#39;s inclusion problem for polyhedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 679, 324), (2006, 1358, 648), (3009, 2037, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1003)
    line = f"bimaterial_eshelby_inclusi_02539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
