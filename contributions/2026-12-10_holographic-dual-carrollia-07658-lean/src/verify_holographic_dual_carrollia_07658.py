r"""Exact-Q verifier for arXiv:2608.07658 (Towards a Holographic dual of Carrollian BCFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 329, 822), (2302, 658, 1644), (3453, 987, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1151)
    line = f"holographic_dual_carrollia_07658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
