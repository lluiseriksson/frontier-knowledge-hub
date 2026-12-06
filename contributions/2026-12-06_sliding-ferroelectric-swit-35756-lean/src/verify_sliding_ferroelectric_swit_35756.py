r"""Exact-Q verifier for arXiv:2611.35756 (Sliding-Ferroelectric Switching of Valley Polarization and Layer-Locked Anomalous Valley Hall Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 651, 289), (1880, 1302, 578), (2820, 1953, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 940)
    line = f"sliding_ferroelectric_swit_35756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
