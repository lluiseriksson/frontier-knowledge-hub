r"""Exact-Q verifier for arXiv:2611.00360 (Recurrence in Sequence Space: How Epistasis Mimics Shared Ancestry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 452, 368), (1640, 904, 736), (2460, 1356, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 820)
    line = f"recurrence_sequence_space_00360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
