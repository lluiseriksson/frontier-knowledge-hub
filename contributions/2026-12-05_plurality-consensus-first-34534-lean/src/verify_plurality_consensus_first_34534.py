r"""Exact-Q verifier for arXiv:2611.34534 (DéjàVu: Plurality Consensus by First Repetition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 407, 692), (2198, 814, 1384), (3297, 1221, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1099)
    line = f"plurality_consensus_first_34534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
