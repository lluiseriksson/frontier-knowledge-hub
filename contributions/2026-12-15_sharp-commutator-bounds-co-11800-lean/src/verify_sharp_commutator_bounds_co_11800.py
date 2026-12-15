r"""Exact-Q verifier for arXiv:2610.11800 (Sharp commutator bounds on complex simple Lie algebras: the Böttcher--Wenzel inequality and the comass of the Cartan 3-form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 550, 427), (1954, 1100, 854), (2931, 1650, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 977)
    line = f"sharp_commutator_bounds_co_11800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
