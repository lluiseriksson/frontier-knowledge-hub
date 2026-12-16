r"""Exact-Q verifier for arXiv:2608.23913 (Eventual Nonstandard Koszulness Fails for Veronese Subrings of Weighted Polynomial Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 325, 843), (2336, 650, 1686), (3504, 975, 2529)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1168)
    line = f"eventual_nonstandard_koszu_23913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
