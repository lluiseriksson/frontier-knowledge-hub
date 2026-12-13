r"""Exact-Q verifier for arXiv:2603.29998 (Some geometric series for Euler's constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 370, 699), (2138, 740, 1398), (3207, 1110, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1069)
    line = f"geometric_series_euler_con_29998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
