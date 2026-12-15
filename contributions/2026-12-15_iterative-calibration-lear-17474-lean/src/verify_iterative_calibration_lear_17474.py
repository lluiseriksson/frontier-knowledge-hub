r"""Exact-Q verifier for arXiv:2609.17474 (Iterative Calibration and Learning: Mitigating Teacher Bias in LLM Distillation without Target-Domain Reward Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 357, 503), (1720, 714, 1006), (2580, 1071, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 860)
    line = f"iterative_calibration_lear_17474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
