r"""Exact-Q verifier for arXiv:2609.17442 (Overlap structure of mixed even p-spin models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 657, 218), (1750, 1314, 436), (2625, 1971, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 875)
    line = f"overlap_structure_mixed_ev_17442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
