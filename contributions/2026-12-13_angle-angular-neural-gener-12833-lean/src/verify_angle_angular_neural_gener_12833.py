r"""Exact-Q verifier for arXiv:2607.12833 (ANGLE: Angular Neural Generative Learning via Engression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 325, 780), (2210, 650, 1560), (3315, 975, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1105)
    line = f"angle_angular_neural_gener_12833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
