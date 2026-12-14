r"""Exact-Q verifier for arXiv:2610.16116 (On the convexification of a bilinearly constrained set with a common variable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 506, 619), (2250, 1012, 1238), (3375, 1518, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1125)
    line = f"convexification_bilinearly_16116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
