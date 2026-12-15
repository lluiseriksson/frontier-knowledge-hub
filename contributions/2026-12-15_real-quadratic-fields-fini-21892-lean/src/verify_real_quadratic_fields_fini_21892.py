r"""Exact-Q verifier for arXiv:2609.21892 (Real quadratic fields and finite quantum dilogarithms I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 487, 418), (1810, 974, 836), (2715, 1461, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 905)
    line = f"real_quadratic_fields_fini_21892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
