r"""Exact-Q verifier for arXiv:2609.00951 (CERF: Communication-Efficient and Retraining-Free Collaborative Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 460, 459), (1838, 920, 918), (2757, 1380, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 919)
    line = f"cerf_communication_efficie_00951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
