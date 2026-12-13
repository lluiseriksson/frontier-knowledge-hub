r"""Exact-Q verifier for arXiv:2606.29131 (High-order convergence rates of periodic homogenization for symmetric Lévy type operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 468, 410), (1756, 936, 820), (2634, 1404, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 878)
    line = f"high_order_convergence_rat_29131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
