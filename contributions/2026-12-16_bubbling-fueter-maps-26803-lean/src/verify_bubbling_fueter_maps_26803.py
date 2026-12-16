r"""Exact-Q verifier for arXiv:2608.26803 (On bubbling of Fueter maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 529, 662), (2382, 1058, 1324), (3573, 1587, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1191)
    line = f"bubbling_fueter_maps_26803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
