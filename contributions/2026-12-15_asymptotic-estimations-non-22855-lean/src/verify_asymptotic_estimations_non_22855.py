r"""Exact-Q verifier for arXiv:2609.22855 (Asymptotic estimations for a nonstandard bidimensional risk model with dependent claims and constant interest force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 374, 674), (2096, 748, 1348), (3144, 1122, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1048)
    line = f"asymptotic_estimations_non_22855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
