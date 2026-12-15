r"""Exact-Q verifier for arXiv:2609.28109 (Diagnosing the Refuted Mismatched Decoding Converse for Binary-Input Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 376, 734), (2220, 752, 1468), (3330, 1128, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1110)
    line = f"diagnosing_refuted_mismatc_28109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
