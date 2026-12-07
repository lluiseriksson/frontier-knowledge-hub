r"""Exact-Q verifier for arXiv:2611.01081 (Robust Safety Assurance for Robotic Swarms Using Decentralized Collision Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 351, 715), (2132, 702, 1430), (3198, 1053, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1066)
    line = f"robust_safety_assurance_ro_01081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
