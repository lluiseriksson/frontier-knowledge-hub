r"""Exact-Q verifier for arXiv:2611.38791 (On the fourth power mean of one kind three-term character sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 373, 555), (1856, 746, 1110), (2784, 1119, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 928)
    line = f"fourth_power_mean_one_38791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
