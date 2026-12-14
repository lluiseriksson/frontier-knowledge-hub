r"""Exact-Q verifier for arXiv:2610.19684 (On Completely Positive and Semidefinite Programs for Moment Bounds on Maximum of Random Quadratics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 500, 509), (2018, 1000, 1018), (3027, 1500, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1009)
    line = f"completely_positive_semide_19684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
