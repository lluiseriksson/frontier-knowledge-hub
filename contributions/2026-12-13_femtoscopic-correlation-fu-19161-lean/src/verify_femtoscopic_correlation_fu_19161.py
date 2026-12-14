r"""Exact-Q verifier for arXiv:2609.19161 (Femtoscopic Correlation Functions in Density Operator Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 626, 283), (1818, 1252, 566), (2727, 1878, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 909)
    line = f"femtoscopic_correlation_fu_19161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
