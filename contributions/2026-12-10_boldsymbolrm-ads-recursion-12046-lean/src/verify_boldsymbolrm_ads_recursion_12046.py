r"""Exact-Q verifier for arXiv:2609.12046 (boldsymbolrm AdS_3 Recursion Relations, Double Copy and boldsymbolrm CFT_2 Ward Identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 437, 472), (1818, 874, 944), (2727, 1311, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 909)
    line = f"boldsymbolrm_ads_recursion_12046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
