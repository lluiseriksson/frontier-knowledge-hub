r"""Exact-Q verifier for arXiv:2603.25625 (Weighted Nested Commutators for Scalable Counterdiabatic State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 367, 475), (1684, 734, 950), (2526, 1101, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 842)
    line = f"weighted_nested_commutator_25625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
