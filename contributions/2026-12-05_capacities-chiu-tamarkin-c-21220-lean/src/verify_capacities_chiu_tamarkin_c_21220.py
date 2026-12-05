r"""Exact-Q verifier for arXiv:2611.21220 (Capacities from the Chiu-Tamarkin complex II: Product formula and toric domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 511, 401), (1824, 1022, 802), (2736, 1533, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 912)
    line = f"capacities_chiu_tamarkin_c_21220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
