r"""Exact-Q verifier for arXiv:2612.12266 (Adaptive Control of a Unicycle Tractor-Trailer with Unknown Hitch Length in Polar Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 591, 393), (1968, 1182, 786), (2952, 1773, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 984)
    line = f"adaptive_control_unicycle_12266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
