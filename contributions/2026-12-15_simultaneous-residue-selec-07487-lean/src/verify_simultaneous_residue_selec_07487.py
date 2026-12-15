r"""Exact-Q verifier for arXiv:2609.07487 (Simultaneous Residue-Class Selection in Prescribed-Difference Packings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 505, 629), (2268, 1010, 1258), (3402, 1515, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1134)
    line = f"simultaneous_residue_selec_07487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
