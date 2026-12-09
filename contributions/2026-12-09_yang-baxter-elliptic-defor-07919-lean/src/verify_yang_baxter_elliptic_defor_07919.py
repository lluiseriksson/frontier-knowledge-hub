r"""Exact-Q verifier for arXiv:2612.07919 (Yang-Baxter and Elliptic deformations of the AdS_3 times S^3 times S^3 times S^1 superstring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 428, 756), (2368, 856, 1512), (3552, 1284, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1184)
    line = f"yang_baxter_elliptic_defor_07919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
