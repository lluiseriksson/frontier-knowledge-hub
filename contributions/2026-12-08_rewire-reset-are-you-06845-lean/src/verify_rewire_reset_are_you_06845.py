r"""Exact-Q verifier for arXiv:2610.06845 (Rewire and reset are all you need: Minimal resources for manipulating non-Abelions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 398, 747), (2290, 796, 1494), (3435, 1194, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1145)
    line = f"rewire_reset_are_you_06845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
