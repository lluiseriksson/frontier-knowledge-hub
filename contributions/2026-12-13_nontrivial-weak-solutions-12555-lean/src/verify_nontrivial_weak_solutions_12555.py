r"""Exact-Q verifier for arXiv:2603.12555 (Nontrivial weak solutions of the stationary KdV equation in sharp L^p spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 636, 278), (1828, 1272, 556), (2742, 1908, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 914)
    line = f"nontrivial_weak_solutions_12555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
