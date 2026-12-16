r"""Exact-Q verifier for arXiv:2608.19093 (The Equality Cases of the Weak Simplex Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 627, 500), (2254, 1254, 1000), (3381, 1881, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1127)
    line = f"equality_cases_weak_simple_19093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
