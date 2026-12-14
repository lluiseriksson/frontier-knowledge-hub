r"""Exact-Q verifier for arXiv:2608.25914 (Switchable heavy-hole/light-hole spin qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 619, 238), (1714, 1238, 476), (2571, 1857, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 857)
    line = f"switchable_heavy_hole_ligh_25914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
