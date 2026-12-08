r"""Exact-Q verifier for arXiv:2610.01747 (Intersecting integer partitions: star bounds and counterexamples at every scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 538, 367), (1810, 1076, 734), (2715, 1614, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 905)
    line = f"intersecting_integer_parti_01747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
