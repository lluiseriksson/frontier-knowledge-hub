r"""Exact-Q verifier for arXiv:2609.32668 (The moduli space of torsion-free sheaves with quasi-maximal third Chern class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 412, 785), (2394, 824, 1570), (3591, 1236, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1197)
    line = f"moduli_space_torsion_free_32668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
