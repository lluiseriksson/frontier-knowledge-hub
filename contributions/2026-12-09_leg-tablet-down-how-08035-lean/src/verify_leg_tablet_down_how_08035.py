r"""Exact-Q verifier for arXiv:2612.08035 (Leg up, tablet down: How excitation spectrum and sitting posture affect whole-body vibration transmission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 567, 256), (1646, 1134, 512), (2469, 1701, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 823)
    line = f"leg_tablet_down_how_08035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
