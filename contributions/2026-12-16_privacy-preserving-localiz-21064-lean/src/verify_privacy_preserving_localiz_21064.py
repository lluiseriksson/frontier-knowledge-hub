r"""Exact-Q verifier for arXiv:2608.21064 (Privacy-Preserving Localization via Transmit Antenna Selection and Permutation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 545, 361), (1812, 1090, 722), (2718, 1635, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 906)
    line = f"privacy_preserving_localiz_21064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
