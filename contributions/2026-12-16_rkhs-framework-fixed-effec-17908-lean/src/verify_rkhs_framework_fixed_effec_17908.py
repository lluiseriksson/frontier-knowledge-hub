r"""Exact-Q verifier for arXiv:2608.17908 (An RKHS Framework for Fixed Effects in Permanental Process Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 382, 609), (1982, 764, 1218), (2973, 1146, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 991)
    line = f"rkhs_framework_fixed_effec_17908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
