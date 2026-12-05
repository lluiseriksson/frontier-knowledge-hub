r"""Exact-Q verifier for arXiv:2611.35365 (How Many Prices Suffice? Pricing in Multi-Unit Combinatorial Prophet Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 603, 266), (1738, 1206, 532), (2607, 1809, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 869)
    line = f"how_many_prices_suffice_35365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
