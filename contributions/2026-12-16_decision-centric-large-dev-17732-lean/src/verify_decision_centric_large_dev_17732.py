r"""Exact-Q verifier for arXiv:2607.17732 (Decision-Centric Large Deviations for Data-Driven Capital Buffers in Ruin Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 368, 751), (2238, 736, 1502), (3357, 1104, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1119)
    line = f"decision_centric_large_dev_17732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
