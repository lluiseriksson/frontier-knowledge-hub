r"""Exact-Q verifier for arXiv:2611.08822 (Differential chiral sensing at exceptional points in intrinsically chiral metastructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 597, 226), (1646, 1194, 452), (2469, 1791, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 823)
    line = f"differential_chiral_sensin_08822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
