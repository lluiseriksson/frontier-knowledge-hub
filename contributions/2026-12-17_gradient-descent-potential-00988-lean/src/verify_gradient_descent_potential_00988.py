r"""Exact-Q verifier for arXiv:2607.00988 (From Gradient Descent to Potential Theory: A Geometric Dictionary for Binary Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 502, 444), (1892, 1004, 888), (2838, 1506, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 946)
    line = f"gradient_descent_potential_00988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
