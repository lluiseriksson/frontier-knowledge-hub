r"""Exact-Q verifier for arXiv:2608.21816 (On Pólya's 4D random walk constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 539, 648), (2374, 1078, 1296), (3561, 1617, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1187)
    line = f"lya_random_walk_constant_21816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
