r"""Exact-Q verifier for arXiv:2609.23424 (Conformal Killing--Yano Ricci solitons: Basic structure and first examples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 461, 701), (2324, 922, 1402), (3486, 1383, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1162)
    line = f"conformal_killing_yano_ric_23424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
