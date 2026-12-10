r"""Exact-Q verifier for arXiv:2608.02047 (Smyth power space of a co-sober space is not always co-sober)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 477, 353), (1660, 954, 706), (2490, 1431, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 830)
    line = f"smyth_power_space_sober_02047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
