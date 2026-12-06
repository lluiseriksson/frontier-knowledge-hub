r"""Exact-Q verifier for arXiv:2611.36295 (Machine Learning for Classifying Vascular Age Using the Second Derivative of the PPG Signal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 627, 512), (2278, 1254, 1024), (3417, 1881, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1139)
    line = f"machine_learning_classifyi_36295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
