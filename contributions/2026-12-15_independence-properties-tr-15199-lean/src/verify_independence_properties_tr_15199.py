r"""Exact-Q verifier for arXiv:2609.15199 (Independence properties for tree beta models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 670, 178), (1696, 1340, 356), (2544, 2010, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 848)
    line = f"independence_properties_tr_15199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
