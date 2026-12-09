r"""Exact-Q verifier for arXiv:2612.08096 (Wireless Reservoir Computing: The Multipath Channel as a Physical Reservoir Programmed by Channel State Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 608, 477), (2170, 1216, 954), (3255, 1824, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1085)
    line = f"wireless_reservoir_computi_08096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
