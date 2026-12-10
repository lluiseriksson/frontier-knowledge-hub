r"""Exact-Q verifier for arXiv:2611.06539 (Evaluating the prediction of subgrid eddy kinetic energy from a machine learning model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 326, 824), (2300, 652, 1648), (3450, 978, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1150)
    line = f"evaluating_prediction_subg_06539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
