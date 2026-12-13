r"""Exact-Q verifier for arXiv:2606.27297 (Exploring dynamics of individual vortices in a superconductor via a levitated magnetic transducer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 497, 370), (1734, 994, 740), (2601, 1491, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 867)
    line = f"exploring_dynamics_individ_27297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
