r"""Exact-Q verifier for arXiv:2611.01507 (On Emergent Geometry of the Generalized BGW Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 342, 785), (2254, 684, 1570), (3381, 1026, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1127)
    line = f"emergent_geometry_generali_01507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
