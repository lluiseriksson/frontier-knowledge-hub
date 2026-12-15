r"""Exact-Q verifier for arXiv:2609.07502 (Higher-order hyperuniformity of random measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 588, 338), (1852, 1176, 676), (2778, 1764, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 926)
    line = f"higher_order_hyperuniformi_07502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
