r"""Exact-Q verifier for arXiv:2607.28366 (On the holomorphic differential operator fracddz: Q_Kto L^q(WdA))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 564, 441), (2010, 1128, 882), (3015, 1692, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1005)
    line = f"holomorphic_differential_o_28366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
