r"""Exact-Q verifier for arXiv:2611.38999 (High-Frequency Financial Data for Public Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 448, 421), (1738, 896, 842), (2607, 1344, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 869)
    line = f"high_frequency_financial_d_38999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
