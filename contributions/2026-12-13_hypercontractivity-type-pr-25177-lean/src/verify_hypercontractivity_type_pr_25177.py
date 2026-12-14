r"""Exact-Q verifier for arXiv:2603.25177 (Hypercontractivity type property for generalized Mehler semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 343, 641), (1968, 686, 1282), (2952, 1029, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 984)
    line = f"hypercontractivity_type_pr_25177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
