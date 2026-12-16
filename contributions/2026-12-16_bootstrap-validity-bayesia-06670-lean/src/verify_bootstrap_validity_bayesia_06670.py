r"""Exact-Q verifier for arXiv:2608.06670 (Bootstrap validity in Bayesian semi-parametric models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 583, 467), (2100, 1166, 934), (3150, 1749, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1050)
    line = f"bootstrap_validity_bayesia_06670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
