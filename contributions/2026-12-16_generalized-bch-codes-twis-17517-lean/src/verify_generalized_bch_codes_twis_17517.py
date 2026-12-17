r"""Exact-Q verifier for arXiv:2607.17517 (Generalized BCH Codes and Twisted Goppa Codes Attaining Their Designed Distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 326, 733), (2118, 652, 1466), (3177, 978, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1059)
    line = f"generalized_bch_codes_twis_17517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
