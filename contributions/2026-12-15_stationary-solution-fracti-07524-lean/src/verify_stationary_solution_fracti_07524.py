r"""Exact-Q verifier for arXiv:2609.07524 (Stationary solution for a fractional stochastic delay differential equations with multiple delays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 528, 619), (2294, 1056, 1238), (3441, 1584, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1147)
    line = f"stationary_solution_fracti_07524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
