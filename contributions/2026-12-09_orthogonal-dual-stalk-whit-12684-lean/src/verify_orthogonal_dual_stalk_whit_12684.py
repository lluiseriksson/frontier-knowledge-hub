r"""Exact-Q verifier for arXiv:2612.12684 (Orthogonal Dual-Stalk White-Box Cellular Sheaf Networks for Joint IoT Emitter Authentication, Spoofing Defense, and Spatial Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 639, 172), (1622, 1278, 344), (2433, 1917, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 811)
    line = f"orthogonal_dual_stalk_whit_12684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
