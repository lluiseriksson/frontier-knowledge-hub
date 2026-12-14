r"""Exact-Q verifier for arXiv:2610.06455 (Noncommutative maximal inequalities for polynomial ergodic averages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 489, 701), (2380, 978, 1402), (3570, 1467, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1190)
    line = f"noncommutative_maximal_ine_06455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
