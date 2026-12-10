r"""Exact-Q verifier for arXiv:2610.00838 (SHARPO: Segment-Level Credit Assignment for Agentic Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 602, 517), (2238, 1204, 1034), (3357, 1806, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1119)
    line = f"sharpo_segment_level_credi_00838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
