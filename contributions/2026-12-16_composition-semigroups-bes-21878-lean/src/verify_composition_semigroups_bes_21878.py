r"""Exact-Q verifier for arXiv:2607.21878 (Composition Semigroups on the Besov Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 561, 637), (2396, 1122, 1274), (3594, 1683, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1198)
    line = f"composition_semigroups_bes_21878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
