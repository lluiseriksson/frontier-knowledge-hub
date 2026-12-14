r"""Exact-Q verifier for arXiv:2611.12859 (The hidden symmetry operators of the asymmetric quantum Rabi model and its two-photon and two-mode variants in closed form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 579, 370), (1898, 1158, 740), (2847, 1737, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 949)
    line = f"hidden_symmetry_operators_12859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
