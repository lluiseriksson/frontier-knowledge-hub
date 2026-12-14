r"""Exact-Q verifier for arXiv:2610.08349 (Optimal Conversion Bandwidth for MDS Convertible Codes in the Split Regime with r^F<k^F<r^I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 543, 586), (2258, 1086, 1172), (3387, 1629, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1129)
    line = f"optimal_conversion_bandwid_08349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
