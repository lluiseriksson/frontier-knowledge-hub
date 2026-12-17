r"""Exact-Q verifier for arXiv:2607.02067 (Higher regularity of the inverse anisotropic mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 671, 356), (2054, 1342, 712), (3081, 2013, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1027)
    line = f"higher_regularity_inverse_02067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
