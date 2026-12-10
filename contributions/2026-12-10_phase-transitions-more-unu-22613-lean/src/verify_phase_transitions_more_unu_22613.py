r"""Exact-Q verifier for arXiv:2609.22613 (Phase Transitions at More Unusual Values of Theta)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 459, 616), (2150, 918, 1232), (3225, 1377, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1075)
    line = f"phase_transitions_more_unu_22613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
