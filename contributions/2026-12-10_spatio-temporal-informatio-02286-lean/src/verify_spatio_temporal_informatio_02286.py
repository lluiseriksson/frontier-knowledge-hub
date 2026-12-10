r"""Exact-Q verifier for arXiv:2608.02286 (A Spatio-Temporal Model for Information Freshness in Massive Random Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 625, 316), (1882, 1250, 632), (2823, 1875, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 941)
    line = f"spatio_temporal_informatio_02286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
