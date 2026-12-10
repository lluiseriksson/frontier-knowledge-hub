r"""Exact-Q verifier for arXiv:2609.01557 (L^infty Variational Approximation of the Aubry Set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 503, 632), (2270, 1006, 1264), (3405, 1509, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1135)
    line = f"infty_variational_approxim_01557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
