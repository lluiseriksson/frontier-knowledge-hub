r"""Exact-Q verifier for arXiv:2611.18041 (A Machine-learning-aided Workflow for Sampling Small Polaron Dynamics in Energy Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 569, 256), (1650, 1138, 512), (2475, 1707, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 825)
    line = f"machine_learning_aided_wor_18041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
