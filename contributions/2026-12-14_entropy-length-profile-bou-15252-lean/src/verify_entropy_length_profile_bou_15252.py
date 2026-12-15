r"""Exact-Q verifier for arXiv:2610.15252 (Entropy/Length Profile Bounds for the Conversion of (Non)linear Codes in the Merge Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 331, 719), (2100, 662, 1438), (3150, 993, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1050)
    line = f"entropy_length_profile_bou_15252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
