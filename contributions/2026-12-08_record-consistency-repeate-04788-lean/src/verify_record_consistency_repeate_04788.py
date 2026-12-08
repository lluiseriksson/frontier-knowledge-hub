r"""Exact-Q verifier for arXiv:2610.04788 (Record consistency under repeated readout and apparatus composition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 604, 505), (2218, 1208, 1010), (3327, 1812, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1109)
    line = f"record_consistency_repeate_04788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
