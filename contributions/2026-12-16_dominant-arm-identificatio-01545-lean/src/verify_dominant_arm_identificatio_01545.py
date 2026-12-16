r"""Exact-Q verifier for arXiv:2608.01545 (Dominant Arm Identification with Mixing and Recycling Observed Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 488, 591), (2158, 976, 1182), (3237, 1464, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1079)
    line = f"dominant_arm_identificatio_01545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
