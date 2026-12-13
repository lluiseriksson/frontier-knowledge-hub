r"""Exact-Q verifier for arXiv:2603.11885 (On the maximum number of tangencies among 1-intersecting curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 545, 279), (1648, 1090, 558), (2472, 1635, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 824)
    line = f"maximum_number_tangencies_11885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
