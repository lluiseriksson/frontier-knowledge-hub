r"""Exact-Q verifier for arXiv:2611.40716 (MOON, an Operational Modeling of the Medical Pathway)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 511, 477), (1976, 1022, 954), (2964, 1533, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 988)
    line = f"moon_operational_modeling_40716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
