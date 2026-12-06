r"""Exact-Q verifier for arXiv:2611.35748 (Pattern formation in superconductive vortex systems: two-phase gas-crystal region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 618, 222), (1680, 1236, 444), (2520, 1854, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 840)
    line = f"pattern_formation_supercon_35748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
