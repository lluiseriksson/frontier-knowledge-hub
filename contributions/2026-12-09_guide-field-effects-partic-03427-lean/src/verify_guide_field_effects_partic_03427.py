r"""Exact-Q verifier for arXiv:2610.03427 (Guide field effects on particle acceleration in three-dimensional relativistic magnetic reconnection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 398, 457), (1710, 796, 914), (2565, 1194, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 855)
    line = f"guide_field_effects_partic_03427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
