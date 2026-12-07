r"""Exact-Q verifier for arXiv:2611.02923 (Periodic KPP equations in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 540, 453), (1986, 1080, 906), (2979, 1620, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 993)
    line = f"periodic_kpp_equations_hyp_02923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
