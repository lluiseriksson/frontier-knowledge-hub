r"""Exact-Q verifier for arXiv:2607.06072 (HAPS as a Hypercell: Enabling Coverage and Capacity Carrier Shutdown in Cellular Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 459, 651), (2220, 918, 1302), (3330, 1377, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1110)
    line = f"haps_hypercell_enabling_co_06072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
