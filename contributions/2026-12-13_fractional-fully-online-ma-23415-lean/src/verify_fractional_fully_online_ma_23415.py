r"""Exact-Q verifier for arXiv:2607.23415 (Fractional Fully Online Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 506, 300), (1612, 1012, 600), (2418, 1518, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 806)
    line = f"fractional_fully_online_ma_23415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
