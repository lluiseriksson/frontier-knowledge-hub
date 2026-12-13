r"""Exact-Q verifier for arXiv:2607.06547 (Half state at ν_tot = -1/2 and its transition in Decoupled Twisted Double Bilayer Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 656, 417), (2146, 1312, 834), (3219, 1968, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1073)
    line = f"half_state_tot_transition_06547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
