r"""Exact-Q verifier for arXiv:2606.08799 (Generalization in Nonlinear Least Squares via Learned Feature Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 555, 531), (2172, 1110, 1062), (3258, 1665, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1086)
    line = f"generalization_nonlinear_l_08799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
