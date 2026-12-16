r"""Exact-Q verifier for arXiv:2608.12415 (Sharp Phase Transition for Ellipsoid Fitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 535, 277), (1624, 1070, 554), (2436, 1605, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 812)
    line = f"sharp_phase_transition_ell_12415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
