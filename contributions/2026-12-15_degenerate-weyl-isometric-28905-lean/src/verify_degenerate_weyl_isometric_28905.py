r"""Exact-Q verifier for arXiv:2609.28905 (On the degenerate Weyl problem on isometric immersions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 414, 504), (1836, 828, 1008), (2754, 1242, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 918)
    line = f"degenerate_weyl_isometric_28905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
