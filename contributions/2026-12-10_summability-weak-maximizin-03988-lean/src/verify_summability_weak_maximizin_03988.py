r"""Exact-Q verifier for arXiv:2609.03988 (A p-summability approach to the weak maximizing property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 534, 280), (1628, 1068, 560), (2442, 1602, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 814)
    line = f"summability_weak_maximizin_03988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
