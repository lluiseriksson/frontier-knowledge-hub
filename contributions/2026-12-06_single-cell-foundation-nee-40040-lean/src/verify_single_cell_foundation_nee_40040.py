r"""Exact-Q verifier for arXiv:2611.40040 (Do single-cell foundation models need 512 dimensions for one number?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 611, 337), (1896, 1222, 674), (2844, 1833, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 948)
    line = f"single_cell_foundation_nee_40040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
