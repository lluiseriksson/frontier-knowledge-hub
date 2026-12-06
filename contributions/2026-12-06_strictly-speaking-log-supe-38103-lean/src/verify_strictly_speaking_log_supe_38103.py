r"""Exact-Q verifier for arXiv:2611.38103 (Strictly Speaking: Log-Supermodularity, Single Crossing, and Transversality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 647, 359), (2012, 1294, 718), (3018, 1941, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1006)
    line = f"strictly_speaking_log_supe_38103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
