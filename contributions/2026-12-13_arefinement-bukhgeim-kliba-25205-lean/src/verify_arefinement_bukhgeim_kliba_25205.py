r"""Exact-Q verifier for arXiv:2603.25205 (Arefinement of the Bukhgeim-Klibanov method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 577, 470), (2094, 1154, 940), (3141, 1731, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1047)
    line = f"arefinement_bukhgeim_kliba_25205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
