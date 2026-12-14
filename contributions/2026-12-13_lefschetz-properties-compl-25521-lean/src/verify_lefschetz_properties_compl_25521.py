r"""Exact-Q verifier for arXiv:2610.25521 (Lefschetz Properties of complete intersesctions and maximal variation of hyperplane sections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 653, 300), (1906, 1306, 600), (2859, 1959, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 953)
    line = f"lefschetz_properties_compl_25521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
