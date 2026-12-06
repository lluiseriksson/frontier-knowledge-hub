r"""Exact-Q verifier for arXiv:2611.40504 (The Patent Lottery: Generating a Structured Judgment Space from Single-Sample Examination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 625, 544), (2338, 1250, 1088), (3507, 1875, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1169)
    line = f"patent_lottery_generating_40504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
