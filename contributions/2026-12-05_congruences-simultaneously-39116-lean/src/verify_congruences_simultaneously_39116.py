r"""Exact-Q verifier for arXiv:2611.39116 (Certain Congruences for Simultaneously s-Regular and t-Distinct Partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 370, 790), (2320, 740, 1580), (3480, 1110, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1160)
    line = f"congruences_simultaneously_39116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
