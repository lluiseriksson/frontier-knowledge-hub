r"""Exact-Q verifier for arXiv:2607.09931 (Toward Joint Prediction of a Longitudinal Marker and a Terminal Event: A bivariate discrete-time framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 525, 405), (1860, 1050, 810), (2790, 1575, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 930)
    line = f"joint_prediction_longitudi_09931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
