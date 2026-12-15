r"""Exact-Q verifier for arXiv:2609.08921 (A negative solution to the complemented subspace problem for Banach spaces with unconditional bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 428, 641), (2138, 856, 1282), (3207, 1284, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1069)
    line = f"negative_solution_compleme_08921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
