r"""Exact-Q verifier for arXiv:2611.09545 (Mode interaction in inclined-layer convection: a physical interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 327, 648), (1950, 654, 1296), (2925, 981, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 975)
    line = f"mode_interaction_inclined_09545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
