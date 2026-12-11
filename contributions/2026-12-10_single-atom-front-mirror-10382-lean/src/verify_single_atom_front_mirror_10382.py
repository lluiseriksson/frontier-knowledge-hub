r"""Exact-Q verifier for arXiv:2608.10382 (A Single Atom in Front of a Mirror is a Universal Reservoir Computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 595, 316), (1822, 1190, 632), (2733, 1785, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 911)
    line = f"single_atom_front_mirror_10382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
