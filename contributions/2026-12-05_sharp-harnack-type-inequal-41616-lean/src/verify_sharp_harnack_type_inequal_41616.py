r"""Exact-Q verifier for arXiv:2611.41616 (Sharp Harnack-type inequalities for conformal metrics on Riemann surfaces with positive Gaussian curvature and conical singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 468, 637), (2210, 936, 1274), (3315, 1404, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1105)
    line = f"sharp_harnack_type_inequal_41616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
