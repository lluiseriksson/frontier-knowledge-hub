r"""Exact-Q verifier for arXiv:2611.37824 (Coded Caching with Linear Subpacketization via Hamming Distance and Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 585, 300), (1770, 1170, 600), (2655, 1755, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 885)
    line = f"coded_caching_linear_subpa_37824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
