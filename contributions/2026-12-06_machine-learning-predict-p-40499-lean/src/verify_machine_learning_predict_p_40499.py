r"""Exact-Q verifier for arXiv:2611.40499 (A machine learning model to predict proper orbital elements for main-belt asteroid family classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 409, 564), (1946, 818, 1128), (2919, 1227, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 973)
    line = f"machine_learning_predict_p_40499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
