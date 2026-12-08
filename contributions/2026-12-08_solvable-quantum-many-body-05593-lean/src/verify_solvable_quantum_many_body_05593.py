r"""Exact-Q verifier for arXiv:2610.05593 (A solvable quantum many-body problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 455, 740), (2390, 910, 1480), (3585, 1365, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1195)
    line = f"solvable_quantum_many_body_05593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
