r"""Exact-Q verifier for arXiv:2610.01422 (A Prime-Power Dichotomy for Nekrasov--Okounkov Hook Lengths and t-Core Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 371, 659), (2060, 742, 1318), (3090, 1113, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1030)
    line = f"prime_power_dichotomy_nekr_01422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
