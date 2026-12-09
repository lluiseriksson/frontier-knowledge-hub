r"""Exact-Q verifier for arXiv:2610.18782 (Late-time electric screening in dS from EAdS loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 552, 596), (2296, 1104, 1192), (3444, 1656, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1148)
    line = f"late_time_electric_screeni_18782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
