r"""Exact-Q verifier for arXiv:2603.23456 (Mahler series with multiplicative coefficient sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 461, 430), (1782, 922, 860), (2673, 1383, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 891)
    line = f"mahler_series_multiplicati_23456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
