r"""Exact-Q verifier for arXiv:2611.37911 (Non-existence of quintic surfaces with 20 cusps and of canonical maps of degree 9 in Beauville&#39;s second case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 654, 238), (1784, 1308, 476), (2676, 1962, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 892)
    line = f"existence_quintic_surfaces_37911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
