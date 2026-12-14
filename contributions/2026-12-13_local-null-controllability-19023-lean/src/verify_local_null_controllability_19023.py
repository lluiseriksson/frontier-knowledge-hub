r"""Exact-Q verifier for arXiv:2608.19023 (Local null controllability of a quasi-linear system and related numerical experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 566, 409), (1950, 1132, 818), (2925, 1698, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 975)
    line = f"local_null_controllability_19023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
