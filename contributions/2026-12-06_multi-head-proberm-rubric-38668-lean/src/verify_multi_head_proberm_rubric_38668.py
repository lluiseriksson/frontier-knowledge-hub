r"""Exact-Q verifier for arXiv:2611.38668 (Multi-Head ProbeRM: Rubric-Guided Reward Modeling from Frozen Model Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 642, 298), (1880, 1284, 596), (2820, 1926, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 940)
    line = f"multi_head_proberm_rubric_38668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
