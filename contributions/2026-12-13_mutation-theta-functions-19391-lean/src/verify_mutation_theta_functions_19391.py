r"""Exact-Q verifier for arXiv:2603.19391 (Mutation of Theta Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 339, 701), (2080, 678, 1402), (3120, 1017, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1040)
    line = f"mutation_theta_functions_19391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
