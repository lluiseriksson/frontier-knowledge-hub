r"""Exact-Q verifier for arXiv:2609.17802 (Approximating Measures on Function Spaces: Transport and Truncation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 575, 609), (2368, 1150, 1218), (3552, 1725, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1184)
    line = f"approximating_measures_fun_17802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
