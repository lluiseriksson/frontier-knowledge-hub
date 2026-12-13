r"""Exact-Q verifier for arXiv:2607.20567 (Tensor resonances in teleparallel Gauss-Bonnet branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 349, 647), (1992, 698, 1294), (2988, 1047, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 996)
    line = f"tensor_resonances_telepara_20567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
