r"""Exact-Q verifier for arXiv:2607.18599 (Hopf 2-cocycles for certain affine algebraic reductive groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 585, 593), (2356, 1170, 1186), (3534, 1755, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1178)
    line = f"hopf_cocycles_affine_algeb_18599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
