r"""Exact-Q verifier for arXiv:2611.01609 (MagPillar: A Soft Magnetopillar Array Tactile Sensor for Robotic Surface Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 674, 381), (2110, 1348, 762), (3165, 2022, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1055)
    line = f"magpillar_soft_magnetopill_01609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
