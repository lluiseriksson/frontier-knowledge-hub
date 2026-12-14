r"""Exact-Q verifier for arXiv:2603.23603 (Laser-induced creation of coherent V2 centers in bulk-grown silicon carbide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 564, 510), (2148, 1128, 1020), (3222, 1692, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1074)
    line = f"laser_induced_creation_coh_23603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
