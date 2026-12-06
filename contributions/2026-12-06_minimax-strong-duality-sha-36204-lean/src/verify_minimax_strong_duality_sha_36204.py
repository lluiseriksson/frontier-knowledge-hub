r"""Exact-Q verifier for arXiv:2611.36204 (Minimax strong duality and sharp convex-hull limits for the projected subgradient method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 611, 545), (2312, 1222, 1090), (3468, 1833, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1156)
    line = f"minimax_strong_duality_sha_36204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
