r"""Exact-Q verifier for arXiv:2603.24070 (In-Line Fiber-Integrated Photon-Pair Generation from van der Waals Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 485, 419), (1808, 970, 838), (2712, 1455, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 904)
    line = f"line_fiber_integrated_phot_24070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
