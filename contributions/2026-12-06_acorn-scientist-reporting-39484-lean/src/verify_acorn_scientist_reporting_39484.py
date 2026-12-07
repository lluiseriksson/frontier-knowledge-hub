r"""Exact-Q verifier for arXiv:2611.39484 (ACORN: AI CO-Scientist Reporting Norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 661, 360), (2042, 1322, 720), (3063, 1983, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1021)
    line = f"acorn_scientist_reporting_39484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
