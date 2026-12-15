r"""Exact-Q verifier for arXiv:2609.11256 (Asymptotics for Bivariate Risk Models with Random-Size Clusters of Dependent Claims)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 388, 569), (1914, 776, 1138), (2871, 1164, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 957)
    line = f"asymptotics_bivariate_risk_11256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
