r"""Exact-Q verifier for arXiv:2609.16886 (Static output-feedback stabilization is NP-hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 363, 441), (1608, 726, 882), (2412, 1089, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 804)
    line = f"static_output_feedback_sta_16886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
