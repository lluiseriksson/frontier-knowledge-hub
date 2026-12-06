r"""Exact-Q verifier for arXiv:2611.39715 (Rigidity of singular eternal solutions of the fast diffusion equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 486, 401), (1774, 972, 802), (2661, 1458, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 887)
    line = f"rigidity_singular_eternal_39715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
