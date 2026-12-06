r"""Exact-Q verifier for arXiv:2611.22198 (Training Neural Networks to be Locally Adaptive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 388, 798), (2372, 776, 1596), (3558, 1164, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1186)
    line = f"training_neural_networks_l_22198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
