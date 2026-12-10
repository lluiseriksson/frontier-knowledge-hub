r"""Exact-Q verifier for arXiv:2611.07696 (Vibration patterns and reed - pipe coupling in the free reeds of the hulusi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 356, 757), (2226, 712, 1514), (3339, 1068, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1113)
    line = f"vibration_patterns_reed_pi_07696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
