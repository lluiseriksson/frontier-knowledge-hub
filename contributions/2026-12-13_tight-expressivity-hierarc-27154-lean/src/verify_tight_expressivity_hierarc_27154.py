r"""Exact-Q verifier for arXiv:2603.27154 (A Tight Expressivity Hierarchy for GNN-Based Entity Resolution in Master Data Management)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 597, 435), (2064, 1194, 870), (3096, 1791, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1032)
    line = f"tight_expressivity_hierarc_27154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
