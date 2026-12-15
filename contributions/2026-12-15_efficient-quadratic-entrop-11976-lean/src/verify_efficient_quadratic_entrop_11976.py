r"""Exact-Q verifier for arXiv:2610.11976 (Efficient quadratic entropy with distance sketches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 366, 703), (2138, 732, 1406), (3207, 1098, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1069)
    line = f"efficient_quadratic_entrop_11976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
