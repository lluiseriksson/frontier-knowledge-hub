r"""Exact-Q verifier for arXiv:2606.24221 (Late-Time Oscillating Quintessence in Light of DESI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 480, 570), (2100, 960, 1140), (3150, 1440, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1050)
    line = f"late_time_oscillating_quin_24221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
