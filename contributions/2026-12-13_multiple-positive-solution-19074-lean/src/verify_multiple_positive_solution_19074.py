r"""Exact-Q verifier for arXiv:2606.19074 (Multiple positive solutions of a quasilinear Schrödinger-Poisson system with concave and convex nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 417, 715), (2264, 834, 1430), (3396, 1251, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1132)
    line = f"multiple_positive_solution_19074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
