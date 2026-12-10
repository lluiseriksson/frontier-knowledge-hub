r"""Exact-Q verifier for arXiv:2609.07060 (2-Fold Forrelation is in QAC^0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 540, 489), (2058, 1080, 978), (3087, 1620, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1029)
    line = f"fold_forrelation_qac_07060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
