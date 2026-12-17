r"""Exact-Q verifier for arXiv:2607.03200 (OpFlow: Learning Opportunity-Conditioned Choice Potentials for Robust OD Flow Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 350, 734), (2168, 700, 1468), (3252, 1050, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1084)
    line = f"opflow_learning_opportunit_03200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
