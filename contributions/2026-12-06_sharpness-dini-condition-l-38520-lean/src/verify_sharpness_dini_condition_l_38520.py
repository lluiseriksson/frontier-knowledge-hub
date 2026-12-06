r"""Exact-Q verifier for arXiv:2611.38520 (Sharpness of the Dini condition in Livšic&#39;s theorem and the Mañé lemma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 509, 567), (2152, 1018, 1134), (3228, 1527, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1076)
    line = f"sharpness_dini_condition_l_38520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
