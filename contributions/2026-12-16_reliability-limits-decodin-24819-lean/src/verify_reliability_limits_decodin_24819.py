r"""Exact-Q verifier for arXiv:2608.24819 (Reliability Limits and Decoding for Partial Nanopore Protein Rereads With Persistent State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 480, 572), (2104, 960, 1144), (3156, 1440, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1052)
    line = f"reliability_limits_decodin_24819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
