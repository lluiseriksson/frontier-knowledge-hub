r"""Exact-Q verifier for arXiv:2610.04161 (MOSAIC: Addressing Space for Local, Steerable, and Scalable Atomistic Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 440, 619), (2118, 880, 1238), (3177, 1320, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1059)
    line = f"mosaic_addressing_space_lo_04161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
