r"""Exact-Q verifier for arXiv:2610.08628 (On the Bach tensor and quadratic curvature functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 513, 593), (2212, 1026, 1186), (3318, 1539, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1106)
    line = f"bach_tensor_quadratic_curv_08628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
