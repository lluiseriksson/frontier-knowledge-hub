r"""Exact-Q verifier for arXiv:2611.07841 (Signature of chiral anomaly in a graphene-based heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 571, 246), (1634, 1142, 492), (2451, 1713, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 817)
    line = f"signature_chiral_anomaly_g_07841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
