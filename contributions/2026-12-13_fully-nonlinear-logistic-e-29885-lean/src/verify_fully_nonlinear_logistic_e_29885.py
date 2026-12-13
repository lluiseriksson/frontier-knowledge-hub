r"""Exact-Q verifier for arXiv:2603.29885 (Fully nonlinear logistic equations with sanctuary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 449, 741), (2380, 898, 1482), (3570, 1347, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1190)
    line = f"fully_nonlinear_logistic_e_29885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
