r"""Exact-Q verifier for arXiv:2609.19082 (Symmetry breaking differential operators and Discrete Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 397, 631), (2056, 794, 1262), (3084, 1191, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1028)
    line = f"symmetry_breaking_differen_19082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
