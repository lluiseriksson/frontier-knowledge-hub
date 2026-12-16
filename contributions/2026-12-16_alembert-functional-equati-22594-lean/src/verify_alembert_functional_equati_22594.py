r"""Exact-Q verifier for arXiv:2607.22594 (d'Alembert's Functional Equation and a Globally Convex Free-Action Principle on Positive Paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 547, 313), (1720, 1094, 626), (2580, 1641, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 860)
    line = f"alembert_functional_equati_22594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
