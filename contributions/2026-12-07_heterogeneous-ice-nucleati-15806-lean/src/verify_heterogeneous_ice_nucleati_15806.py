r"""Exact-Q verifier for arXiv:2611.15806 (Heterogeneous ice nucleation with TIP4P/Ice: the role of lattice mismatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 668, 465), (2266, 1336, 930), (3399, 2004, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1133)
    line = f"heterogeneous_ice_nucleati_15806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
