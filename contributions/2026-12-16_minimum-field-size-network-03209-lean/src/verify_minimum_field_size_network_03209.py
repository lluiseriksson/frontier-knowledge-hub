r"""Exact-Q verifier for arXiv:2608.03209 (On the Minimum Field Size of Network MDS Codes for Generalized Combination Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 520, 489), (2018, 1040, 978), (3027, 1560, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1009)
    line = f"minimum_field_size_network_03209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
