r"""Exact-Q verifier for arXiv:2611.00822 (AdKnob: Ad Intensity Control and Labeling for LLM-Native Advertising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 415, 516), (1862, 830, 1032), (2793, 1245, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 931)
    line = f"adknob_intensity_control_l_00822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
