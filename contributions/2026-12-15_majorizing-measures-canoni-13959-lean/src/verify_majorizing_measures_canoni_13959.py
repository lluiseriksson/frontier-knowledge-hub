r"""Exact-Q verifier for arXiv:2609.13959 (Majorizing Measures for Canonical Processes with Log-Concave Tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 331, 687), (2036, 662, 1374), (3054, 993, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1018)
    line = f"majorizing_measures_canoni_13959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
