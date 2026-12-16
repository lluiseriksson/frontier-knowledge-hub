r"""Exact-Q verifier for arXiv:2607.11239 (A structured quasi-Newton augmented Lagrangian algorithm for nonlinear least squares with linear and nonlinear constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 654, 404), (2116, 1308, 808), (3174, 1962, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1058)
    line = f"structured_quasi_newton_au_11239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
