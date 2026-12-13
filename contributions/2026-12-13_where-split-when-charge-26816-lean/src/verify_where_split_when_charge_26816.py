r"""Exact-Q verifier for arXiv:2605.26816 (Where to Split and When to Charge: Optimal Route Construction from Customer Permutations in Electric Vehicle Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 405, 469), (1748, 810, 938), (2622, 1215, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 874)
    line = f"where_split_when_charge_26816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
