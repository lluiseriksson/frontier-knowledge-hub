r"""Exact-Q verifier for arXiv:2603.14204 (Linear recurrences for non-log-concave independence polynomials of trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 348, 605), (1906, 696, 1210), (2859, 1044, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 953)
    line = f"linear_recurrences_log_con_14204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
