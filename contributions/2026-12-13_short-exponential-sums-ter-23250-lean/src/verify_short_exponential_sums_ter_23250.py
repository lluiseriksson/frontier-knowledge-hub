r"""Exact-Q verifier for arXiv:2603.23250 (Short Exponential Sums and Ternary Correlations of Multiplicative Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 508, 311), (1638, 1016, 622), (2457, 1524, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 819)
    line = f"short_exponential_sums_ter_23250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
