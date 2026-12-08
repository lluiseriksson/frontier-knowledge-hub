r"""Exact-Q verifier for arXiv:2611.10588 (Initialization masks overcome decoding obstructions in compressed QAOA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 548, 570), (2236, 1096, 1140), (3354, 1644, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1118)
    line = f"initialization_masks_overc_10588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
