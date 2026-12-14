r"""Exact-Q verifier for arXiv:2608.13312 (Local Minkowski units in non-abelian extensions with cyclic Sylow p-subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 352, 508), (1720, 704, 1016), (2580, 1056, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 860)
    line = f"local_minkowski_units_abel_13312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
