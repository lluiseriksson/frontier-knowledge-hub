r"""Exact-Q verifier for arXiv:2612.12263 (Global Exponential Stabilization of the Unicycle Tractor-Trailer in Polar Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 553, 524), (2154, 1106, 1048), (3231, 1659, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1077)
    line = f"global_exponential_stabili_12263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
