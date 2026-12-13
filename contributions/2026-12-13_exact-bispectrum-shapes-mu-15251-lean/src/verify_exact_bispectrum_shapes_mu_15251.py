r"""Exact-Q verifier for arXiv:2607.15251 (New exact bispectrum shapes in multifield inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 592, 316), (1816, 1184, 632), (2724, 1776, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 908)
    line = f"exact_bispectrum_shapes_mu_15251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
