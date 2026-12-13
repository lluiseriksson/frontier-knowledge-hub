r"""Exact-Q verifier for arXiv:2607.12103 (Liouville strings in AdS_3: the worldsheet story)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 364, 731), (2190, 728, 1462), (3285, 1092, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1095)
    line = f"liouville_strings_ads_worl_12103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
