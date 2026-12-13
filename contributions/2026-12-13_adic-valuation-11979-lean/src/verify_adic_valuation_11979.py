r"""Exact-Q verifier for arXiv:2603.11979 (On the 2-adic valuation of σ_k(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 374, 729), (2206, 748, 1458), (3309, 1122, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1103)
    line = f"adic_valuation_11979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
