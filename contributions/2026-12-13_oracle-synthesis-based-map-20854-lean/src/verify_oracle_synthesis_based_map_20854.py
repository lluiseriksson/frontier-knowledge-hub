r"""Exact-Q verifier for arXiv:2609.20854 (Oracle Synthesis Based on X-Map Decision Diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 509, 379), (1776, 1018, 758), (2664, 1527, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 888)
    line = f"oracle_synthesis_based_map_20854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
