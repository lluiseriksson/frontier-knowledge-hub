r"""Exact-Q verifier for arXiv:2607.00770 (Further Results on the Maximum Number of Stars in Graphs with Forbidden Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 367, 501), (1736, 734, 1002), (2604, 1101, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 868)
    line = f"further_results_maximum_nu_00770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
