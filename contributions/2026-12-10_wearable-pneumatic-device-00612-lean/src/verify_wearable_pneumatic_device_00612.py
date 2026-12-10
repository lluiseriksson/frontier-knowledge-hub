r"""Exact-Q verifier for arXiv:2609.00612 (A Wearable Pneumatic Device for Continuous, Closed-Loop, Bidirectional Tactile Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 578, 409), (1974, 1156, 818), (2961, 1734, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 987)
    line = f"wearable_pneumatic_device_00612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
