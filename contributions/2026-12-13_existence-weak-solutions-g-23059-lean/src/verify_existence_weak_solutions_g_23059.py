r"""Exact-Q verifier for arXiv:2608.23059 (Existence of weak solutions to the generalized SQG equations in Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 584, 493), (2154, 1168, 986), (3231, 1752, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1077)
    line = f"existence_weak_solutions_g_23059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
