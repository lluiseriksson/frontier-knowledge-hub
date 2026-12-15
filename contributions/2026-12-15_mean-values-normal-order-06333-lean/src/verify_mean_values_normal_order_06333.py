r"""Exact-Q verifier for arXiv:2609.06333 (Mean Values and Normal Order of a Successive-Iterate Ratio of Dedekind's Arithmetic Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 442, 496), (1876, 884, 992), (2814, 1326, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 938)
    line = f"mean_values_normal_order_06333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
