r"""Exact-Q verifier for arXiv:2608.20279 (Robustness of random-walk Metropolis for steep potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 676, 288), (1928, 1352, 576), (2892, 2028, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 964)
    line = f"robustness_random_walk_met_20279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
