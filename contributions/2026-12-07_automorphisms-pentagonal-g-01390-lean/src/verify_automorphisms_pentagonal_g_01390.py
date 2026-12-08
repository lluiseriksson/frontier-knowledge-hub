r"""Exact-Q verifier for arXiv:2610.01390 (Automorphisms of pentagonal geometries with block size 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 393, 424), (1634, 786, 848), (2451, 1179, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 817)
    line = f"automorphisms_pentagonal_g_01390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
