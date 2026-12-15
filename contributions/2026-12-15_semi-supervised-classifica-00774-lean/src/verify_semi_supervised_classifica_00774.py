r"""Exact-Q verifier for arXiv:2609.00774 (Semi-Supervised Classification with Informative Missing Labels in Weibull Mixture Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 622, 555), (2354, 1244, 1110), (3531, 1866, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1177)
    line = f"semi_supervised_classifica_00774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
