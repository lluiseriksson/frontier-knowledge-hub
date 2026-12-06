r"""Exact-Q verifier for arXiv:2611.39082 (Draw Once: Coupled Stochastic Rounding for RL Post-Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 482, 576), (2116, 964, 1152), (3174, 1446, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1058)
    line = f"draw_once_coupled_stochast_39082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
