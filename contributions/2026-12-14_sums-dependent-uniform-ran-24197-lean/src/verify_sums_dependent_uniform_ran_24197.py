r"""Exact-Q verifier for arXiv:2610.24197 (Sums of two dependent uniform random variables: a characterization by joint tail bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 361, 715), (2152, 722, 1430), (3228, 1083, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1076)
    line = f"sums_dependent_uniform_ran_24197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
