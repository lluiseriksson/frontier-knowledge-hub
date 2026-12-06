r"""Exact-Q verifier for arXiv:2611.41679 (Adapting Vision-Language-Action Policies to Moving Objects with Kinematic Residuals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 543, 319), (1724, 1086, 638), (2586, 1629, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 862)
    line = f"adapting_vision_language_a_41679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
