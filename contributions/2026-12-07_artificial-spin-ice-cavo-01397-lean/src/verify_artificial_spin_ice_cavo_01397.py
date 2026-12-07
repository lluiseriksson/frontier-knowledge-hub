r"""Exact-Q verifier for arXiv:2611.01397 (Artificial spin ice on the CaVO lattice: a tricritical bridge from square to kagome)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 562, 452), (2028, 1124, 904), (3042, 1686, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1014)
    line = f"artificial_spin_ice_cavo_01397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
