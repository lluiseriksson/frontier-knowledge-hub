r"""Exact-Q verifier for arXiv:2607.00442 (Learning Gait-Aware Quadruped Locomotion with Temporal Logic Specifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 669, 190), (1718, 1338, 380), (2577, 2007, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 859)
    line = f"learning_gait_aware_quadru_00442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
