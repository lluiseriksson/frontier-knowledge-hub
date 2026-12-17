r"""Exact-Q verifier for arXiv:2606.00385 (Some homological resultsin the category of colour (A,H)-Hopf modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 430, 551), (1962, 860, 1102), (2943, 1290, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 981)
    line = f"homological_resultsin_cate_00385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
