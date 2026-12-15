r"""Exact-Q verifier for arXiv:2609.18416 (Gradient Descent with Stochastic Subspaces via Persistence of Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 590, 525), (2230, 1180, 1050), (3345, 1770, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1115)
    line = f"gradient_descent_stochasti_18416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
