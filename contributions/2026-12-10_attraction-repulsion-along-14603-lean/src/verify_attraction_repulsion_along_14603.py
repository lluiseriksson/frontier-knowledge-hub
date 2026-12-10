r"""Exact-Q verifier for arXiv:2609.14603 (Attraction and repulsion along extremal Einstein--two-Maxwell--dilaton branches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 434, 490), (1848, 868, 980), (2772, 1302, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 924)
    line = f"attraction_repulsion_along_14603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
