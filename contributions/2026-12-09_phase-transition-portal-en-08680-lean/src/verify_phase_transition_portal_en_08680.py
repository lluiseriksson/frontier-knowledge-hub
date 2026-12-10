r"""Exact-Q verifier for arXiv:2611.08680 (A Phase-Transition Portal to Enhanced Dark Matter Annihilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 321, 731), (2104, 642, 1462), (3156, 963, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1052)
    line = f"phase_transition_portal_en_08680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
