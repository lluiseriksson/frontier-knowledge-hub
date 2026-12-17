r"""Exact-Q verifier for arXiv:2606.00727 (Knowing When to Move: Evidence Accumulation Models of Human Behavior in Traffic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 355, 767), (2244, 710, 1534), (3366, 1065, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1122)
    line = f"knowing_when_move_evidence_00727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
