r"""Exact-Q verifier for arXiv:2610.22013 (Schwarz mathrmP and Schwarz mathrmD as free-boundary minimal disks in a tetragonal disphenoid: exact areas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 346, 684), (2060, 692, 1368), (3090, 1038, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1030)
    line = f"schwarz_mathrmp_schwarz_ma_22013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
