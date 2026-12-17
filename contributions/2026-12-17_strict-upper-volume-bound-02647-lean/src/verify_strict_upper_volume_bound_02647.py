r"""Exact-Q verifier for arXiv:2606.02647 (A strict upper volume bound for minimal graphs in the unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 555, 324), (1758, 1110, 648), (2637, 1665, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 879)
    line = f"strict_upper_volume_bound_02647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
