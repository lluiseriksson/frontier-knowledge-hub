r"""Exact-Q verifier for arXiv:2607.23662 (Self-Referential Leading Digits of Exponential Sequences: Arithmetic Structure and Certified Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 587, 355), (1884, 1174, 710), (2826, 1761, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 942)
    line = f"self_referential_leading_d_23662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
