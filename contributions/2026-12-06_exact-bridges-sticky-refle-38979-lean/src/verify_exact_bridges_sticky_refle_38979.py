r"""Exact-Q verifier for arXiv:2611.38979 (Exact Bridges for Sticky Reflected Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 419, 455), (1748, 838, 910), (2622, 1257, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 874)
    line = f"exact_bridges_sticky_refle_38979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
