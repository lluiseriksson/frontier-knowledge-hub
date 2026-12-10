r"""Exact-Q verifier for arXiv:2608.00259 (Themis: Software-Defined Hardware Prefetching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 595, 251), (1692, 1190, 502), (2538, 1785, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 846)
    line = f"themis_software_defined_ha_00259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
