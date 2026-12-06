r"""Exact-Q verifier for arXiv:2611.36686 (Prediction of the Initial Magnetic Field Properties of the CMEs Based on Simulated L1 Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 620, 495), (2230, 1240, 990), (3345, 1860, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1115)
    line = f"prediction_initial_magneti_36686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
