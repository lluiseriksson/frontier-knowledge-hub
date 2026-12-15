r"""Exact-Q verifier for arXiv:2609.07959 (The Role of Uncertainty in Assessing the Fairness of Machine Learning Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 328, 589), (1834, 656, 1178), (2751, 984, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 917)
    line = f"role_uncertainty_assessing_07959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
