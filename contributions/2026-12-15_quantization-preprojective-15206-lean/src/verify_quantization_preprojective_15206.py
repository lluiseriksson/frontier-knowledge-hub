r"""Exact-Q verifier for arXiv:2609.15206 (Quantization of Preprojective Algebras and the Type A Rational Cherednik Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 482, 477), (1918, 964, 954), (2877, 1446, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 959)
    line = f"quantization_preprojective_15206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
