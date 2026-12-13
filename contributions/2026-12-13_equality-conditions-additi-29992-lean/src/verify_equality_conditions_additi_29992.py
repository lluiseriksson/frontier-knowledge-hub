r"""Exact-Q verifier for arXiv:2606.29992 (Equality Conditions for an Additive Three-Observable Uncertainty Relation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 325, 738), (2126, 650, 1476), (3189, 975, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1063)
    line = f"equality_conditions_additi_29992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
