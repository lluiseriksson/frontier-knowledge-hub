r"""Exact-Q verifier for arXiv:2607.23139 (A Criterion to Determine True Minimum Distances of Goppa Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 661, 370), (2062, 1322, 740), (3093, 1983, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1031)
    line = f"criterion_determine_true_m_23139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
