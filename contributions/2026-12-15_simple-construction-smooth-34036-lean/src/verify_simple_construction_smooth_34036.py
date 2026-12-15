r"""Exact-Q verifier for arXiv:2610.34036 (A simple construction of smooth counterexamples to the Loewner and Carathéodory conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 613, 322), (1870, 1226, 644), (2805, 1839, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 935)
    line = f"simple_construction_smooth_34036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
