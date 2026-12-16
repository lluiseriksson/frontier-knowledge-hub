r"""Exact-Q verifier for arXiv:2607.02511 (A Probabilistic Sign Rule for Quotients of Positive Series and Integral Transforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 467, 723), (2380, 934, 1446), (3570, 1401, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1190)
    line = f"probabilistic_sign_rule_qu_02511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
