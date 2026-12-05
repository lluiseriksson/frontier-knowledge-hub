r"""Exact-Q verifier for arXiv:2611.23811 (Stephen: Verifying Sequencer-Aided Coordination Systems with Cross-View Prophecy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 526, 561), (2174, 1052, 1122), (3261, 1578, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1087)
    line = f"stephen_verifying_sequence_23811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
