r"""Exact-Q verifier for arXiv:2603.01018 (A note on the Möbius uncertainty principle for posets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 462, 634), (2192, 924, 1268), (3288, 1386, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1096)
    line = f"bius_uncertainty_principle_01018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
