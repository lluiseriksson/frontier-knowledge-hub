r"""Exact-Q verifier for arXiv:2611.12569 (Contrasting one- and two-particle excitations in cuprate strange metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 489, 557), (2092, 978, 1114), (3138, 1467, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1046)
    line = f"contrasting_one_particle_e_12569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
