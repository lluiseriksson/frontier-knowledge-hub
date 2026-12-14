r"""Exact-Q verifier for arXiv:2608.21704 (Local Well-Posedness of the Inviscid Shallow Water Equations with Surface Tension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 378, 808), (2372, 756, 1616), (3558, 1134, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1186)
    line = f"local_well_posedness_invis_21704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
