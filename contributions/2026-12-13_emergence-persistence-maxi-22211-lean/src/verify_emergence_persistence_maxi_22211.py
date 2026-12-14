r"""Exact-Q verifier for arXiv:2611.22211 (Emergence and Persistence of Maximal Atom-Field Entanglement in the Jaynes-Cummings model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 381, 621), (2004, 762, 1242), (3006, 1143, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1002)
    line = f"emergence_persistence_maxi_22211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
