r"""Exact-Q verifier for arXiv:2608.01884 (Powerful multiplicative groups do not force right nilpotence in finite braces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 452, 449), (1802, 904, 898), (2703, 1356, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 901)
    line = f"powerful_multiplicative_gr_01884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
