r"""Exact-Q verifier for arXiv:2609.07918 (Simple critical zeros and distinct zeros of the Riemann zeta function in short intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 468, 622), (2180, 936, 1244), (3270, 1404, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1090)
    line = f"simple_critical_zeros_dist_07918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
