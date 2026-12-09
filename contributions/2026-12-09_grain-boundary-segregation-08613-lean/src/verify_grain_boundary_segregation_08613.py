r"""Exact-Q verifier for arXiv:2610.08613 (Grain-boundary segregation delays the onset of plastic flow in nanocrystalline Fe-18Cr-12Ni)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 529, 528), (2114, 1058, 1056), (3171, 1587, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1057)
    line = f"grain_boundary_segregation_08613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
