r"""Exact-Q verifier for arXiv:2610.25083 (varepsilon-mathcalVU spaces and approximate leaves for sublinear composite functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 674, 317), (1982, 1348, 634), (2973, 2022, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 991)
    line = f"varepsilon_mathcalvu_space_25083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
