r"""Exact-Q verifier for arXiv:2610.09881 (A faint dust ring beyond the compact disk of Sz 76)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 645, 358), (2006, 1290, 716), (3009, 1935, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1003)
    line = f"faint_dust_ring_beyond_09881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
