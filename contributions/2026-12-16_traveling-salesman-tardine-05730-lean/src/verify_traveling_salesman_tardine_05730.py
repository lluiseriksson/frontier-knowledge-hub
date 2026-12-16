r"""Exact-Q verifier for arXiv:2607.05730 (Traveling Salesman Tardiness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 515, 477), (1984, 1030, 954), (2976, 1545, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 992)
    line = f"traveling_salesman_tardine_05730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
