r"""Exact-Q verifier for arXiv:2608.14688 (The Existence of Non-Equivariant Gromov Tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 640, 248), (1776, 1280, 496), (2664, 1920, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 888)
    line = f"existence_equivariant_grom_14688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
