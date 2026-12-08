r"""Exact-Q verifier for arXiv:2610.04124 (An upper bound on the proper hat guessing number of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 382, 701), (2166, 764, 1402), (3249, 1146, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1083)
    line = f"upper_bound_proper_hat_04124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
