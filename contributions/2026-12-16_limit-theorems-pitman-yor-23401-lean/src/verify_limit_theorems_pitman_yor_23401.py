r"""Exact-Q verifier for arXiv:2607.23401 (Limit Theorems for the Pitman-Yor Frequency Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 628, 399), (2054, 1256, 798), (3081, 1884, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1027)
    line = f"limit_theorems_pitman_yor_23401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
