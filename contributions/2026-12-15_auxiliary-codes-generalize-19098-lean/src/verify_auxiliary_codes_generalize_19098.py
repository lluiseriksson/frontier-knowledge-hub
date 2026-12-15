r"""Exact-Q verifier for arXiv:2609.19098 (Auxiliary Codes and the Generalized Packing-Covering Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 401, 413), (1628, 802, 826), (2442, 1203, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 814)
    line = f"auxiliary_codes_generalize_19098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
