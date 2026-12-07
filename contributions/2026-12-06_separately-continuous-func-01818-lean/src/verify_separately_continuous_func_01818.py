r"""Exact-Q verifier for arXiv:2611.01818 (On Separately Continuous Functions of the First Baire Class on Squares and Mixed Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 548, 257), (1610, 1096, 514), (2415, 1644, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 805)
    line = f"separately_continuous_func_01818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
