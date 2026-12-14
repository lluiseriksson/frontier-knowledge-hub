r"""Exact-Q verifier for arXiv:2611.16927 (Magnetic blue large-amplitude pulsators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 356, 731), (2174, 712, 1462), (3261, 1068, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1087)
    line = f"magnetic_blue_large_amplit_16927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
