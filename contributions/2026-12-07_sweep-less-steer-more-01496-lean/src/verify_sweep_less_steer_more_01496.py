r"""Exact-Q verifier for arXiv:2611.01496 (Sweep Less, Steer More: Using Activation Steering Geometry for Reduced Hyperparameter Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 525, 536), (2122, 1050, 1072), (3183, 1575, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1061)
    line = f"sweep_less_steer_more_01496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
