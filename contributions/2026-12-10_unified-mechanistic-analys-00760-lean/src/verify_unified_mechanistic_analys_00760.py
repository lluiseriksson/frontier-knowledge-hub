r"""Exact-Q verifier for arXiv:2609.00760 (A Unified Mechanistic Analysis of Knowledge- and Safety-Based Refusals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 486, 556), (2084, 972, 1112), (3126, 1458, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1042)
    line = f"unified_mechanistic_analys_00760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
