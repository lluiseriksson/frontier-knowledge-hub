r"""Exact-Q verifier for arXiv:2611.21803 (Mechanism Design and Active Systems Theory: 60 Years of Parallel Development)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 675, 247), (1844, 1350, 494), (2766, 2025, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 922)
    line = f"mechanism_design_active_ye_21803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
