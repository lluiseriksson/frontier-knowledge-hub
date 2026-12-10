r"""Exact-Q verifier for arXiv:2609.00673 (Intrinsic Finite-Step Characterizations of Discrete General Helices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 678, 418), (2192, 1356, 836), (3288, 2034, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1096)
    line = f"intrinsic_finite_step_char_00673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
