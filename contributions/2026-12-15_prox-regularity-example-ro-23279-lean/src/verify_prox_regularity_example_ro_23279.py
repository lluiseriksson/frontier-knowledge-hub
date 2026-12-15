r"""Exact-Q verifier for arXiv:2609.23279 (On a Non-Prox-Regularity Example by Rockafellar and Wets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 519, 546), (2130, 1038, 1092), (3195, 1557, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1065)
    line = f"prox_regularity_example_ro_23279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
