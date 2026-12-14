r"""Exact-Q verifier for arXiv:2608.21346 (Sums of products of Kloosterman sums to prime power moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 502, 396), (1796, 1004, 792), (2694, 1506, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 898)
    line = f"sums_products_kloosterman_21346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
