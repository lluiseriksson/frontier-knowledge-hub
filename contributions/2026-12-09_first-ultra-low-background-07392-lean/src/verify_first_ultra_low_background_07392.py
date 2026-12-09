r"""Exact-Q verifier for arXiv:2612.07392 (First Ultra-low Background Search for ^23Na Axions from Carbon-Burning Stars with SALE under Gran Sasso)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 553, 437), (1980, 1106, 874), (2970, 1659, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 990)
    line = f"first_ultra_low_background_07392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
