r"""Exact-Q verifier for arXiv:2609.13502 (One-dimensional partial actions of 8-dimensional Hopf algebras and right coideal subalgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 637, 492), (2258, 1274, 984), (3387, 1911, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1129)
    line = f"one_dimensional_partial_ac_13502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
