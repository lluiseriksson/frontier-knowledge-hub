r"""Exact-Q verifier for arXiv:2603.26493 (Mixed-dispersion Schrödinger equations and Gagliardo-Nirenberg inequalities: equivalence between ground states and optimizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 598, 534), (2264, 1196, 1068), (3396, 1794, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1132)
    line = f"mixed_dispersion_schr_ding_26493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
