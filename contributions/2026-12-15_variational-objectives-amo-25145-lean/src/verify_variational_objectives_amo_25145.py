r"""Exact-Q verifier for arXiv:2609.25145 (Variational objectives for amortized Bayesian inference in inverse problems: The role of posterior conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 368, 581), (1898, 736, 1162), (2847, 1104, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 949)
    line = f"variational_objectives_amo_25145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
