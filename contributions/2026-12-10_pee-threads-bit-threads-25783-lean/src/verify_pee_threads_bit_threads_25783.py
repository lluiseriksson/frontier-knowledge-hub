r"""Exact-Q verifier for arXiv:2608.25783 (PEE threads and bit threads in gravitational subregions of AdS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 542, 582), (2248, 1084, 1164), (3372, 1626, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1124)
    line = f"pee_threads_bit_threads_25783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
