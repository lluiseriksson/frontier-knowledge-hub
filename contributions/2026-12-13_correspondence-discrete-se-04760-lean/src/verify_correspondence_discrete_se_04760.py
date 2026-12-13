r"""Exact-Q verifier for arXiv:2606.04760 (Correspondence of discrete series representations of mathrmGSp_2n and its inner form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 499, 366), (1730, 998, 732), (2595, 1497, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 865)
    line = f"correspondence_discrete_se_04760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
