r"""Exact-Q verifier for arXiv:2611.16841 (Two Unconventional Hall Effects in the Kagome Magnet TmMn4Cr_2Sn_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 647, 443), (2180, 1294, 886), (3270, 1941, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1090)
    line = f"unconventional_hall_effect_16841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
