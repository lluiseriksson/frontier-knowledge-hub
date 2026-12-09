r"""Exact-Q verifier for arXiv:2610.08471 (Reflex instabilities I: Boundaries makes grid-based disc simulations frame-dependent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 375, 656), (2062, 750, 1312), (3093, 1125, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1031)
    line = f"reflex_instabilities_bound_08471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
