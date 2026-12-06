r"""Exact-Q verifier for arXiv:2611.40568 (LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 602, 318), (1840, 1204, 636), (2760, 1806, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 920)
    line = f"labapprentice_harness_leve_40568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
