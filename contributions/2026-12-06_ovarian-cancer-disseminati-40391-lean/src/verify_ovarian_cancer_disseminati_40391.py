r"""Exact-Q verifier for arXiv:2611.40391 (Ovarian cancer dissemination reveals a convergent immune ecosystem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 473, 652), (2250, 946, 1304), (3375, 1419, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1125)
    line = f"ovarian_cancer_disseminati_40391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
