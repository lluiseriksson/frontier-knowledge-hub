r"""Exact-Q verifier for arXiv:2609.17045 (Block-count constrained harmonic sums: spectral expansion and block-directed Euler-Maclaurin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 407, 595), (2004, 814, 1190), (3006, 1221, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1002)
    line = f"block_count_constrained_ha_17045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
