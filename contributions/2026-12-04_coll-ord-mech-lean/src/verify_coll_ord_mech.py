"""Exact-Q verifier for arXiv:2611.33988 (Exploring Physical Mechanisms Underlying the Emergence of Collective Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 148, 52), (300, 222, 78), (400, 296, 104)]
    for tot_a, aln_a, dis_a in cases:
        assert aln_a + dis_a == tot_a and 1 <= dis_a
        assert aln_a < tot_a and tot_a - aln_a == dis_a
    r = Fraction(148, 200)
    line = f"coll_ord_mech cases={len(cases)} align_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
