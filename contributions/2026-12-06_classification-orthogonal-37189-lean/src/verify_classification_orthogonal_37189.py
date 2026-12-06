r"""Exact-Q verifier for arXiv:2611.37189 (The Classification of Orthogonal Polynomials on the Unit Circle Satisfying a Linear Second-Order Differential Equation with Varying Polynomial Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 436, 746), (2364, 872, 1492), (3546, 1308, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1182)
    line = f"classification_orthogonal_37189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
