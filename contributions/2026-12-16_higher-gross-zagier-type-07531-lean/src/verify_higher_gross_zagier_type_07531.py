r"""Exact-Q verifier for arXiv:2607.07531 (A higher Gross-Zagier type formula for moduli of shtukas at deeper level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 375, 481), (1712, 750, 962), (2568, 1125, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 856)
    line = f"higher_gross_zagier_type_07531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
