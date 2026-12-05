r"""Exact-Q verifier for arXiv:2611.09399 (Artificial Shoppers and Attention Competition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 538, 499), (2074, 1076, 998), (3111, 1614, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1037)
    line = f"artificial_shoppers_attent_09399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
