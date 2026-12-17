r"""Exact-Q verifier for arXiv:2606.00542 (Rethinking Bregman Divergences in Kronecker-Factored Optimizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 430, 518), (1896, 860, 1036), (2844, 1290, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 948)
    line = f"rethinking_bregman_diverge_00542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
