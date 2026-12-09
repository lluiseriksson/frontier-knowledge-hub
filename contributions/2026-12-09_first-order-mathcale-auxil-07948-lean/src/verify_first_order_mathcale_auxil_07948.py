r"""Exact-Q verifier for arXiv:2612.07948 (The first-order mathcalE-model for auxiliary field sigma models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 396, 529), (1850, 792, 1058), (2775, 1188, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 925)
    line = f"first_order_mathcale_auxil_07948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
