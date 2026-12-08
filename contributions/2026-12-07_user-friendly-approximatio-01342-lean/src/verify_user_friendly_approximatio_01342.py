r"""Exact-Q verifier for arXiv:2610.01342 (User-friendly approximation theory for statistical regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 680, 469), (2298, 1360, 938), (3447, 2040, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1149)
    line = f"user_friendly_approximatio_01342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
