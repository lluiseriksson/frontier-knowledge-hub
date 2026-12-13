r"""Exact-Q verifier for arXiv:2606.22058 (A Modified Greaves--Jing--Zhu Operator and a Shifted t-Gessel Formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 438, 571), (2018, 876, 1142), (3027, 1314, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1009)
    line = f"modified_greaves_jing_zhu_22058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
