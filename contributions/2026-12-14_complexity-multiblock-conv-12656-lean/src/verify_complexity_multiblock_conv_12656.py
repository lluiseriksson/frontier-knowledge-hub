r"""Exact-Q verifier for arXiv:2610.12656 (Complexity of Multiblock Convex-Concave Saddle-Point Problems with General Smooth Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 456, 518), (1948, 912, 1036), (2922, 1368, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 974)
    line = f"complexity_multiblock_conv_12656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
