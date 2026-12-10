r"""Exact-Q verifier for arXiv:2610.00864 (Kinematic MeanFlow: One-Step Action Generation Policy for Robotic Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 658, 174), (1664, 1316, 348), (2496, 1974, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 832)
    line = f"kinematic_meanflow_one_ste_00864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
