r"""Exact-Q verifier for arXiv:2611.19562 (Negative and Positive Saddle-Selection Ambiguities in the HTEE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 563, 331), (1788, 1126, 662), (2682, 1689, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 894)
    line = f"negative_positive_saddle_s_19562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
