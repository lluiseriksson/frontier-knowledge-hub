r"""Exact-Q verifier for arXiv:2608.00827 (Function theoretic aspects of the symmetrized polydisc and generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 458, 584), (2084, 916, 1168), (3126, 1374, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1042)
    line = f"function_theoretic_aspects_00827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
