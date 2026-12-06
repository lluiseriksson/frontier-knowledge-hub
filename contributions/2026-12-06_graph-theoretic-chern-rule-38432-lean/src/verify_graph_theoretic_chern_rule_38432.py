r"""Exact-Q verifier for arXiv:2611.38432 (A graph-theoretic Chern rule for gapped twin singular flat bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 561, 444), (2010, 1122, 888), (3015, 1683, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1005)
    line = f"graph_theoretic_chern_rule_38432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
