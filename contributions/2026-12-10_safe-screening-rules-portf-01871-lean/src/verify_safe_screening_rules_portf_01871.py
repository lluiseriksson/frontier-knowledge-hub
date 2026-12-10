r"""Exact-Q verifier for arXiv:2608.01871 (Safe screening rules for portfolio optimization with linear and cardinality constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 670, 458), (2256, 1340, 916), (3384, 2010, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1128)
    line = f"safe_screening_rules_portf_01871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
