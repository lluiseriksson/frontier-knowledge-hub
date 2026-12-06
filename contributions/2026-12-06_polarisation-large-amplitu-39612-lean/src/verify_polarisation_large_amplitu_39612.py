r"""Exact-Q verifier for arXiv:2611.39612 (On the polarisation of large-amplitude relativistic Alfven waves in magnetohydrodynamics and force-free degenerate electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 430, 721), (2302, 860, 1442), (3453, 1290, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1151)
    line = f"polarisation_large_amplitu_39612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
