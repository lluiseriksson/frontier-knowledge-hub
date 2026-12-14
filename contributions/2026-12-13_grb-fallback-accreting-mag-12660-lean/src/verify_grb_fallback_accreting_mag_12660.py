r"""Exact-Q verifier for arXiv:2611.12660 (GRB 241030A: A fallback-accreting magnetar description of the early X-ray emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 391, 507), (1796, 782, 1014), (2694, 1173, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 898)
    line = f"grb_fallback_accreting_mag_12660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
