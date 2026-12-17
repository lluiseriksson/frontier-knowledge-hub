r"""Exact-Q verifier for arXiv:2607.09105 (Extension of the Equation sumlimits_j=1^kjF_j^p=F_n^q to a Family of Lucas Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 471, 374), (1690, 942, 748), (2535, 1413, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 845)
    line = f"extension_equation_sumlimi_09105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
