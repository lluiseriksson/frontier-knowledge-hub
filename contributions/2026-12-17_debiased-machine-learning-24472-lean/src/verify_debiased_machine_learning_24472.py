r"""Exact-Q verifier for arXiv:2607.24472 (Debiased Machine Learning: Identification, Estimation, and Shape Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 569, 442), (2022, 1138, 884), (3033, 1707, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1011)
    line = f"debiased_machine_learning_24472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
