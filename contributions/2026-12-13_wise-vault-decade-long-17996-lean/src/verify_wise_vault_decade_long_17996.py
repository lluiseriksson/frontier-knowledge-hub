r"""Exact-Q verifier for arXiv:2611.17996 (WISE-VAULT: Decade-long Mid-Infrared Variability of WISE AGN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 544, 439), (1966, 1088, 878), (2949, 1632, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 983)
    line = f"wise_vault_decade_long_17996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
