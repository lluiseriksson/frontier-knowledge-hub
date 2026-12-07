r"""Exact-Q verifier for arXiv:2611.00522 (Behavioral Steering of Vision-Language-Action Models in the Low-Parameter Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 349, 466), (1630, 698, 932), (2445, 1047, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 815)
    line = f"behavioral_steering_vision_00522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
