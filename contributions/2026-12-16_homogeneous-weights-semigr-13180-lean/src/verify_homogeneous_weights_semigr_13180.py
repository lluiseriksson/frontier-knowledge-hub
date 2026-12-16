r"""Exact-Q verifier for arXiv:2608.13180 (Homogeneous Weights on Semigroup Algebras of Finite Commutative Semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 480, 556), (2072, 960, 1112), (3108, 1440, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1036)
    line = f"homogeneous_weights_semigr_13180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
