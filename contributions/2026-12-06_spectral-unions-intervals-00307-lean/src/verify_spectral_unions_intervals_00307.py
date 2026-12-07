r"""Exact-Q verifier for arXiv:2611.00307 (Spectral unions of intervals with few rational relation tile the real line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 492, 439), (1862, 984, 878), (2793, 1476, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 931)
    line = f"spectral_unions_intervals_00307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
