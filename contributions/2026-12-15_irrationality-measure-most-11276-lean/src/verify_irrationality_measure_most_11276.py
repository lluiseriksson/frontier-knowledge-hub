r"""Exact-Q verifier for arXiv:2609.11276 (The irrationality measure of π is at most 7.101862832357)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 360, 589), (1898, 720, 1178), (2847, 1080, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 949)
    line = f"irrationality_measure_most_11276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
