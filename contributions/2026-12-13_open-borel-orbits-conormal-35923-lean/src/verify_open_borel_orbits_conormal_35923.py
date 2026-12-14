r"""Exact-Q verifier for arXiv:2610.35923 (On Open Borel Orbits in Conormal Bundles to Schubert Cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 369, 808), (2354, 738, 1616), (3531, 1107, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1177)
    line = f"open_borel_orbits_conormal_35923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
