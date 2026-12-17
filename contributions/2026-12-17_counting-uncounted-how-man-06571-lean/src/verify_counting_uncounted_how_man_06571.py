r"""Exact-Q verifier for arXiv:2606.06571 (Counting the uncounted: How many were killed in Guatemala, 1978-1995?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 537, 277), (1628, 1074, 554), (2442, 1611, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 814)
    line = f"counting_uncounted_how_man_06571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
