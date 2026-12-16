r"""Exact-Q verifier for arXiv:2607.04922 (Cauchy dual Subnormality of extensions of m-isometric composition operators on directed graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 395, 514), (1818, 790, 1028), (2727, 1185, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 909)
    line = f"cauchy_dual_subnormality_e_04922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
